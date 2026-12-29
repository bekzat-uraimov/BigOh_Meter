import { afterEach, beforeEach, expect, test, vi } from "vitest";
import { buildReport } from "../../src/report";
import { runBenchmark, type Hooks, type Interpreter } from "../../src/runner";
import type { PackBundle, Report } from "../../src/types";

const bundle: PackBundle = {
  pack: {
    slug: "demo", title: "Demo", unit: "numbers", sizes: [10, 100, 1000, 10000], baseline: "fast",
    solutions: [
      { id: "fast", label: "Hash map", time: "O(n)", space: "O(n)" },
      { id: "slow", label: "Brute force", time: "O(n^2)", space: "O(1)", maxSize: 1000 },
    ],
    why: { fast: "", slow: "It checks every pair." },
  },
  generator: "",
  sources: { fast: "fast code", slow: "slow code" },
};

type Message = { op: string; sol: string; size: number; python_cache?: boolean };
const cost: Record<string, (n: number) => number> = { you: (n) => n * 2e-6, fast: (n) => n * 1e-6, slow: (n) => n * n * 1e-7 };

/** A fake Python. answer() may return a reply, "hang", or "crash". */
function setup(answer: (m: Message) => object | "hang" | "crash" | undefined = () => undefined) {
  const log: Message[] = [];
  let boots = 0;
  const boot = (): Interpreter => {
    boots++;
    return {
      kill: () => {},
      call: (raw) => {
        const m = raw as Message;
        log.push(m);
        const special = answer(m);
        if (special === "hang") return new Promise(() => {});
        if (special === "crash") return Promise.reject(new Error("RangeError"));
        if (special) return Promise.resolve(special as Record<string, unknown>);
        const perCall = m.sol ? cost[m.sol]!(m.size) : 0;
        const replies: Record<string, object> = {
          load: {}, check: { ok: true }, calibrate: { reps: 1, seconds: 0.02, mutates: false },
          sample: { perCall }, memory: { bytes: m.size * 8 },
        };
        return Promise.resolve(replies[m.op] as Record<string, unknown>);
      },
    };
  };
  const hooks = { boot, prelude: "", progress: () => {}, whenVisible: async () => {}, cancelled: new Promise<void>(() => {}) };
  return { log, hooks, boots: () => boots };
}

beforeEach(() => void vi.useFakeTimers());
afterEach(() => void vi.useRealTimers());

async function run(hooks: Hooks) {
  const result = runBenchmark(bundle, "user code", hooks);
  await vi.runAllTimersAsync();
  return result;
}

test("a normal run becomes a report", async () => {
  const outcome = await run(setup().hooks);
  if (outcome.state !== "done") throw new Error(outcome.state);
  const report = buildReport(bundle, outcome.raw, "user code");

  expect(report.size).toBe(1000);
  expect(report.rounds).toBe(15);
  expect(report.rows.map((r) => r.id)).toEqual(["fast", "you", "slow"]);
  expect(report.headline).toBe('2x slower than "Hash map", 50x faster than "Brute force"');
  expect(report.verdict).toEqual({
    tone: "good", title: "Yay! That's fast", hint: '50x faster than "Brute force"', note: "You can do even better: our best is 2x faster.",
  });
  expect(report.rows[1]!.timeGrowth!.words).toBe("close to linear");
  expect(report.rows[2]!.timeGrowth!.words).toBe("close to quadratic");
  expect(report.notes).toContain('"Brute force" was too slow for bigger inputs.');
});

test("an early result has the minimum rounds and no growth yet", async () => {
  const seen: Report[] = [];
  await run({ ...setup().hooks, early: (raw) => seen.push(buildReport(bundle, raw, "user code")) });

  expect(seen).toHaveLength(1);
  expect(seen[0]!.rounds).toBe(7);
  expect(seen[0]!.verdict.title).toBe("Yay! That's fast");
  expect(seen[0]!.rows.some((r) => r.timeGrowth)).toBe(false);
});

test("every block has one sample of each solution", async () => {
  const { hooks, log } = setup();
  await run(hooks);
  const first = log.filter((m) => m.op === "sample" && m.size === 1000);
  for (let i = 0; i < 45; i += 3) {
    expect(new Set(first.slice(i, i + 3).map((m) => m.sol)).size).toBe(3);
  }
});

test("a hanging call is stopped and the rest still runs", async () => {
  const { hooks, boots } = setup((m) => (m.op === "calibrate" && m.sol === "you" && m.size === 1000 ? "hang" : undefined));
  const outcome = await run(hooks);
  if (outcome.state !== "done") throw new Error(outcome.state);

  expect(boots()).toBe(2);
  expect(outcome.raw.graphSize).toBe(100);
  expect(outcome.raw.cells.you![1000]!.status).toBe("too slow");
  expect(outcome.raw.cells.you![10000]!.status).toBe("too slow");
  expect(outcome.raw.cells.fast![10000]!.samples).toHaveLength(15);
});

test("a crash restarts everything with the Python cache", async () => {
  let python = false;
  const { hooks } = setup((m) => {
    if (m.op === "load") python = m.python_cache!;
    return m.op === "calibrate" && m.sol === "you" && !python ? "crash" : undefined;
  });
  const outcome = await run(hooks);
  if (outcome.state !== "done") throw new Error(outcome.state);

  expect(outcome.raw.pythonCache).toBe(true);
  expect(buildReport(bundle, outcome.raw, "").notes.join()).toContain("slower one");
});

test("a mismatch is reported without timing", async () => {
  const { hooks, log } = setup((m) => (m.op === "check" ? { ok: false, input: "[1]", got: "2", want: "3" } : undefined));
  expect(await run(hooks)).toEqual({ state: "mismatch", input: "[1]", got: "2", want: "3" });
  expect(log.some((m) => m.op === "sample")).toBe(false);
});

test("code that raises is a crash, not a mismatch", async () => {
  const { hooks } = setup((m) => (m.op === "check" ? { ok: false, raised: "IndexError: x", input: "[1]" } : undefined));
  expect(await run(hooks)).toEqual({ state: "raised", message: "IndexError: x", input: "[1]" });
});

test("an import error is an error, not a mismatch", async () => {
  const { hooks } = setup((m) => (m.op === "check" ? { error: "ModuleNotFoundError: numpy" } : undefined));
  expect(await run(hooks)).toEqual({ state: "error", message: "ModuleNotFoundError: numpy" });
});

test("cancel stops a run at once", async () => {
  const { hooks } = setup((m) => (m.op === "sample" ? "hang" : undefined));
  const cancelled = new Promise<void>((resolve) => setTimeout(resolve, 100));
  expect(await run({ ...hooks, cancelled })).toEqual({ state: "cancelled" });
});
