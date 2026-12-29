import { benchmark, startPython } from "../../src/engine";
import type { PackBundle, PanelState } from "../../src/types";

declare global {
  interface Window {
    bench(slug: string, code: string): Promise<PanelState & { seconds: number }>;
    source(slug: string, id: string): Promise<string>;
    smoke(slug: string): Promise<string>;
  }
}

window.bench = async (slug, code) => {
  const start = performance.now();
  const state = await benchmark(slug, code, {
    boot: startPython,
    whenVisible: async () => {},
    cancelled: new Promise(() => {}),
    progress: () => {},
  });
  return { ...state, seconds: (performance.now() - start) / 1000 };
};

window.source = async (slug, id) => {
  const bundle = (await (await fetch(`packs/${slug}.json`)).json()) as PackBundle;
  return bundle.sources[id]!;
};

/** Run both solutions at every size without judging speed, so several packs can run side by side. */
window.smoke = async (slug) => {
  const bundle = (await (await fetch(`packs/${slug}.json`)).json()) as PackBundle;
  const prelude = await (await fetch("python/prelude.py")).text();
  const { pack, generator, sources } = bundle;
  const python = startPython();
  try {
    const ask = async (message: object) => {
      const reply = await python.call(message);
      if (typeof reply.error === "string") throw new Error(`${JSON.stringify(message).slice(0, 60)}: ${reply.error}`);
      return reply;
    };
    await ask({ op: "load", pack, generator, sources, prelude, python_cache: false });
    for (const { id, maxSize } of pack.solutions) {
      if (!(await ask({ op: "check", sol: id })).ok) return `${id}: answers differ`;
      for (const size of pack.sizes.filter((n) => n <= (maxSize ?? Infinity))) {
        await ask({ op: "calibrate", sol: id, size });
        await ask({ op: "memory", sol: id, size });
      }
    }
    return "ok";
  } catch (e) {
    return String(e);
  } finally {
    python.kill();
  }
};
