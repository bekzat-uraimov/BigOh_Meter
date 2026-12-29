import { buildReport } from "./report";
import { runBenchmark, type Hooks, type Interpreter } from "./runner";
import type { PackBundle, PanelState, Progress, Report } from "./types";

/** Start a worker. Python begins loading right away. */
export function startPython(): Interpreter {
  const worker = new Worker("bench.worker.js", { type: "module" });
  const waiting = new Map<number, { resolve(v: Record<string, unknown>): void; reject(e: Error): void }>();
  let next = 0;
  const fail = (message: string) => {
    for (const w of waiting.values()) w.reject(new Error(message));
    waiting.clear();
  };
  worker.onmessage = (event: MessageEvent<{ id: number; reply?: string; crash?: string }>) => {
    const { id, reply, crash } = event.data;
    const w = waiting.get(id);
    waiting.delete(id);
    if (reply === undefined) w?.reject(new Error(crash));
    else w?.resolve(JSON.parse(reply) as Record<string, unknown>);
  };
  worker.onerror = (e) => fail(e.message || "The worker stopped.");
  return {
    call: (message) =>
      new Promise((resolve, reject) => {
        waiting.set(++next, { resolve, reject });
        worker.postMessage({ id: next, message });
      }),
    kill: () => worker.terminate(),
  };
}

export async function benchmark(
  slug: string,
  code: string,
  hooks: Pick<Hooks, "boot" | "whenVisible" | "cancelled"> & { progress(p: Progress): void; early?(report: Report): void },
): Promise<PanelState> {
  const [bundle, prelude] = await Promise.all([
    fetch(`packs/${slug}.json`).then((r) => r.json() as Promise<PackBundle>),
    fetch("python/prelude.py").then((r) => r.text()),
  ]);
  const outcome = await runBenchmark(bundle, code, {
    ...hooks,
    prelude,
    early: (raw) => hooks.early?.(buildReport(bundle, raw, code)),
  });
  switch (outcome.state) {
    case "done":
      return { kind: "result", report: buildReport(bundle, outcome.raw, code) };
    case "mismatch":
      return { kind: "mismatch", slug, input: outcome.input, got: outcome.got, want: outcome.want };
    case "raised":
      return { kind: "crash", message: outcome.message, input: outcome.input };
    case "error":
      return { kind: "crash", message: outcome.message };
    default:
      return { kind: outcome.state };
  }
}
