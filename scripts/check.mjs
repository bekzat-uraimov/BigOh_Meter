// Everything that does not measure time, run side by side.
import { spawn } from "node:child_process";
import path from "node:path";

const root = path.join(import.meta.dirname, "..");
const extension = path.join(root, "extension");
const bin = (name) => path.join(extension, "node_modules/.bin", name);
const jobs = [
  ["types", extension, bin("tsc"), "--noEmit"],
  ["lint", extension, bin("eslint"), "src", "tests", "art"],
  ["unit tests", extension, bin("vitest"), "run"],
  ["Python tests", root, "uv", "run", "pytest", "-q"],
  ["pack correctness", root, "uv", "run", "pipeline/validate.py", "--only", "correctness"],
  ["build", root, "node", "extension/build.mjs"],
];

const run = ([name, cwd, command, ...args]) =>
  new Promise((resolve) => {
    const child = spawn(command, args, { cwd });
    let output = "";
    child.stdout.on("data", (d) => (output += d));
    child.stderr.on("data", (d) => (output += d));
    child.on("error", (e) => (output += e.message));
    child.on("close", (code) => resolve({ name, code, output }));
  });

const results = await Promise.all(jobs.map(run));
for (const { name, code, output } of results) {
  console.log(`${code === 0 ? "PASS" : "FAIL"} ${name}`);
  console.log(code === 0 ? `  ${output.trim().split("\n").at(-1)}` : output);
}
process.exit(results.some((r) => r.code !== 0) ? 1 : 0);
