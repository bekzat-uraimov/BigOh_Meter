import { build } from "esbuild";
import path from "node:path";

/** src/cloud.ts as one script, for a page to run. */
export async function cloudScript(): Promise<string> {
  const result = await build({
    entryPoints: [path.join(import.meta.dirname, "../src/cloud.ts")],
    bundle: true, write: false, format: "iife", globalName: "Cloud", loader: { ".glsl": "text" },
  });
  return result.outputFiles[0]!.text;
}
