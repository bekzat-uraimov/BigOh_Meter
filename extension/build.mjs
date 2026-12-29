// Builds the extension into dist/. With --gate, also adds the page the timing gates drive.
import { build } from "esbuild";
import { cp, mkdir, readdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";

const gate = process.argv.includes("--gate");
const root = import.meta.dirname;
const out = path.join(root, gate ? "dist-gate" : "dist");
const packs = path.join(root, "../packs");
const text = (...parts) => readFile(path.join(...parts), "utf8");

await rm(out, { recursive: true, force: true });
for (const dir of ["packs", "python", "vendor/pyodide"]) await mkdir(path.join(out, dir), { recursive: true });

const shared = { bundle: true, outdir: out, target: "chrome116", loader: { ".css": "text", ".glsl": "text" }, logLevel: "warning" };
const src = (name) => path.join(root, "src", `${name}.ts`);
await Promise.all([
  build({ ...shared, format: "iife", entryPoints: ["page-hook", "content", "offscreen", "background"].map(src) }),
  build({ ...shared, format: "esm", entryPoints: [src("bench.worker")] }),
  gate && build({ ...shared, format: "iife", entryPoints: { gate: path.join(root, "tests/gate/page.ts") } }),
]);

const { version } = JSON.parse(await text(root, "package.json"));
const name = /NAME = "(.+)"/.exec(await text(root, "src/config.ts"))[1];
const manifest = JSON.parse(await text(root, "manifest.json"));
await writeFile(path.join(out, "manifest.json"), JSON.stringify({ ...manifest, name, version }, null, 2));
await writeFile(path.join(out, "offscreen.html"), '<!doctype html><meta charset="utf-8"><script src="offscreen.js"></script>\n');
if (gate) await writeFile(path.join(out, "gate.html"), '<!doctype html><meta charset="utf-8"><title>gate</title><script src="gate.js"></script>\n');

for (const dir of ["icons", "cloud", "licenses"]) await cp(path.join(root, dir), path.join(out, dir), { recursive: true });
for (const file of ["harness.py", "prelude.py"]) await cp(path.join(root, "python", file), path.join(out, "python", file));
for (const file of ["pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json"]) {
  await cp(path.join(root, "node_modules/pyodide", file), path.join(out, "vendor/pyodide", file));
}

const slugs = (await readdir(packs, { withFileTypes: true })).filter((d) => d.isDirectory()).map((d) => d.name).sort();
await Promise.all(slugs.map(async (slug) => {
  const pack = JSON.parse(await text(packs, slug, "pack.json"));
  const sources = Object.fromEntries(await Promise.all(
    pack.solutions.map(async (s) => [s.id, await text(packs, slug, s.files.python)]),
  ));
  // Only the validator needs these two.
  delete pack.limits;
  pack.solutions.forEach((s) => delete s.cost);
  const generator = await text(packs, slug, "generator.py");
  await writeFile(path.join(out, "packs", `${slug}.json`), JSON.stringify({ pack, generator, sources }));
}));
await writeFile(path.join(out, "packs/index.json"), JSON.stringify(slugs));
console.log(`built ${path.basename(out)} with ${slugs.length} packs`);
