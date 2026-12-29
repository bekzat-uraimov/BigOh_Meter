import { USER, type Cell, type Outcome, type PackBundle, type Progress, type RawRun } from "./types";

export const BLOCKS = 15;
export const MIN_BLOCKS = 7;
const BLOCK_BUDGET_MS = 20_000;
const CALL_LIMIT_MS = 5_000;
const LOAD_LIMIT_MS = 60_000;
const CHECK_LIMIT_MS = 15_000;
/** Calibration repeats a call until a sample is long enough, so it needs more than one call's time. */
const CALIBRATE_LIMIT_MS = CALL_LIMIT_MS + 1_000;
const MEMORY_LIMIT_MS = 10_000;
/** A sample longer than this cannot be repeated often enough inside the budget. */
const LONGEST_SAMPLE_S = 0.8;

/** One Python interpreter in its own worker. */
export interface Interpreter {
  /** Resolves with the reply, or rejects when the interpreter dies. */
  call(message: object): Promise<Record<string, unknown>>;
  kill(): void;
}

export interface Hooks {
  boot(): Interpreter;
  prelude: string;
  progress(p: Progress): void;
  /** Called once the graph has its minimum rounds. The same cells keep filling afterwards. */
  early?(raw: RawRun): void;
  /** Resolves once the LeetCode tab is visible. */
  whenVisible(): Promise<void>;
  /** Resolves when the user cancels. */
  cancelled: Promise<void>;
}

class Cancelled extends Error {}
class NeedsPythonCache extends Error {}

type Reply = { ok: Record<string, unknown> } | { fail: Exclude<Cell["status"], "ok">; error: string };
interface Plan {
  sol: string;
  size: number;
  reps: number;
  seconds: number;
  mutates: boolean;
}

function shuffle<T>(items: T[]): T[] {
  const out = [...items];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [out[i], out[j]] = [out[j]!, out[i]!];
  }
  return out;
}

export async function runBenchmark(bundle: PackBundle, code: string, hooks: Hooks): Promise<Outcome> {
  let run = new Run(bundle, code, hooks, false);
  try {
    return await run.measure();
  } catch (e) {
    if (e instanceof Cancelled) return { state: "cancelled" };
    if (!(e instanceof NeedsPythonCache)) throw e;
  } finally {
    run.close();
  }
  run = new Run(bundle, code, hooks, true);
  try {
    return await run.measure();
  } catch (e) {
    if (e instanceof Cancelled) return { state: "cancelled" };
    throw e;
  } finally {
    run.close();
  }
}

class Run {
  private python: Interpreter | null = null;
  private cells: RawRun["cells"] = {};
  private ids: string[];

  constructor(
    private bundle: PackBundle,
    private code: string,
    private hooks: Hooks,
    private pythonCache: boolean,
  ) {
    this.ids = [USER, ...bundle.pack.solutions.map((s) => s.id)];
  }

  close(): void {
    this.python?.kill();
    this.python = null;
  }

  async measure(): Promise<Outcome> {
    const { pack } = this.bundle;
    this.hooks.progress({ text: "Checking answers", fraction: 0.02 });
    const check = await this.call({ op: "check", sol: USER }, CHECK_LIMIT_MS);
    if ("fail" in check) {
      return check.fail === "too slow" ? { state: "timeout" } : { state: "error", message: check.error };
    }
    if (!check.ok.ok) {
      const { input, got, want, raised } = check.ok as Record<string, string>;
      if (raised !== undefined) return { state: "raised", message: raised, input: input! };
      return { state: "mismatch", input: input!, got: got!, want: want! };
    }

    const plans = await this.calibrate();
    const graphSize = [...pack.sizes].reverse().find((n) => this.ids.every((id) => plans.has(`${id} ${n}`)));
    if (graphSize === undefined) return { state: "timeout" };

    // Growth uses the largest three sizes each solution can run.
    const largest = new Map(
      this.ids.map((id) => [id, new Set(pack.sizes.filter((n) => plans.has(`${id} ${n}`)).slice(-3))]),
    );
    const all = [...plans.values()];
    const graph = all.filter((p) => p.size === graphSize);
    const growth = all.filter((p) => p.size !== graphSize && largest.get(p.sol)!.has(p.size));
    const rest = all.filter((p) => !graph.includes(p) && !growth.includes(p));
    await this.sampleStages([graph, growth, rest], () => {
      if (graph.some((p) => this.cells[p.sol]![p.size]!.status !== "ok")) return;
      this.hooks.early?.({ graphSize, cells: this.cells, pythonCache: this.pythonCache });
    });
    await this.measureMemory([...graph, ...growth, ...rest]);
    return { state: "done", raw: { graphSize, cells: this.cells, pythonCache: this.pythonCache } };
  }

  /** Find repeat counts, smallest size first. After one failure, larger sizes are skipped. */
  private async calibrate(): Promise<Map<string, Plan>> {
    const { pack } = this.bundle;
    const plans = new Map<string, Plan>();
    const stopped = new Set<string>();
    let step = 0;
    for (const size of pack.sizes) {
      for (const sol of this.ids) {
        const fraction = 0.05 + (0.2 * step++) / (pack.sizes.length * this.ids.length);
        this.hooks.progress({ text: "Finding a fair number of repeats", fraction });
        const cells = (this.cells[sol] ??= {});
        const max = pack.solutions.find((s) => s.id === sol)?.maxSize ?? Infinity;
        if (size > max || stopped.has(sol)) {
          cells[size] = { status: size > max ? "skipped" : "too slow", samples: [] };
          continue;
        }
        const reply = await this.call({ op: "calibrate", sol, size }, CALIBRATE_LIMIT_MS);
        if ("fail" in reply) {
          cells[size] = { status: reply.fail, error: reply.error, samples: [] };
          stopped.add(sol);
          continue;
        }
        const { reps, seconds, mutates } = reply.ok as { reps: number; seconds: number; mutates: boolean };
        if (seconds > LONGEST_SAMPLE_S) {
          cells[size] = { status: "too slow", samples: [] };
          stopped.add(sol);
          continue;
        }
        cells[size] = { status: "ok", samples: [] };
        plans.set(`${sol} ${size}`, { sol, size, reps, seconds, mutates });
      }
    }
    // Give every solution the same treatment at a size where any of them changes its input.
    for (const p of plans.values()) {
      p.mutates = [...plans.values()].some((q) => q.size === p.size && q.mutates);
    }
    return plans;
  }

  private async sampleStages(stages: Plan[][], early: () => void): Promise<void> {
    const start = performance.now();
    let spent = 0;
    let done = 0;
    const total = stages.reduce((n, s) => n + s.length, 0) * BLOCKS;
    for (const [index, stage] of stages.entries()) {
      for (let block = 0; block < BLOCKS && stage.length; block++) {
        // The graph always gets its minimum. The other stages only use what is left.
        const mustRun = index === 0 && block < MIN_BLOCKS;
        if (!mustRun && spent > BLOCK_BUDGET_MS) return;
        for (const p of shuffle(stage)) {
          const cell = this.cells[p.sol]![p.size]!;
          cell.samples[block] = null;
          done++;
          if (cell.status !== "ok") continue;
          const before = performance.now();
          const reply = await this.call(
            { op: "sample", sol: p.sol, size: p.size, reps: p.reps, fresh: p.mutates },
            CALIBRATE_LIMIT_MS + p.seconds * 4000,
          );
          spent += performance.now() - before;
          if ("fail" in reply) {
            cell.status = reply.fail;
            cell.error = reply.error;
          } else {
            cell.samples[block] = reply.ok.perCall as number;
          }
          this.hooks.progress({
            text: `Round ${block + 1} of ${BLOCKS}`,
            fraction: 0.25 + 0.65 * Math.max(done / total, Math.min(1, (performance.now() - start) / 60_000)),
          });
        }
        if (index === 0 && block === MIN_BLOCKS - 1) early();
      }
    }
  }

  private async measureMemory(plans: Plan[]): Promise<void> {
    for (const [i, p] of plans.entries()) {
      this.hooks.progress({ text: "Measuring memory", fraction: 0.9 + (0.1 * i) / plans.length });
      const reply = await this.call({ op: "memory", sol: p.sol, size: p.size }, MEMORY_LIMIT_MS);
      if ("ok" in reply) this.cells[p.sol]![p.size]!.bytes = reply.ok.bytes as number;
    }
  }

  /** Send one request, restarting Python first if the last request killed it. */
  private async call(message: object, limitMs: number): Promise<Reply> {
    await this.race(this.hooks.whenVisible());
    if (!this.python) {
      this.python = this.hooks.boot();
      const { pack, generator, sources } = this.bundle;
      const load = {
        op: "load",
        pack,
        generator,
        sources: { ...sources, [USER]: this.code },
        prelude: this.hooks.prelude,
        python_cache: this.pythonCache,
      };
      const reply = await this.send(load, LOAD_LIMIT_MS);
      if ("fail" in reply) return reply;
    }
    return this.send(message, limitMs);
  }

  private async send(message: object, limitMs: number): Promise<Reply> {
    let timer: ReturnType<typeof setTimeout> | undefined;
    const late = new Promise<"late">((resolve) => (timer = setTimeout(() => resolve("late"), limitMs)));
    try {
      const reply = await this.race(Promise.race([this.python!.call(message), late]));
      if (reply === "late") {
        this.close();
        return { fail: "too slow", error: "" };
      }
      if (typeof reply.error === "string") return { fail: "failed", error: reply.error };
      return { ok: reply };
    } catch (e) {
      this.close();
      if (e instanceof Cancelled) throw e;
      // Deep recursion through the C lru_cache overflows the browser's stack and kills Python.
      if (!this.pythonCache) throw new NeedsPythonCache();
      return { fail: "too deep", error: "The recursion is too deep for Python in the browser." };
    } finally {
      clearTimeout(timer);
    }
  }

  private race<T>(work: Promise<T>): Promise<T> {
    const stop = this.hooks.cancelled.then(() => {
      throw new Cancelled();
    });
    return Promise.race([work, stop]);
  }
}
