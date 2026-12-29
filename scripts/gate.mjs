// The measurable gate items of one phase: npm run gate -- N
// Runs one thing at a time, because other work would spoil the timings.
import { spawnSync } from "node:child_process";
import path from "node:path";

const root = path.join(import.meta.dirname, "..");
const extension = path.join(root, "extension");
const timing = (...args) => [extension, "node", "tests/gate/gate.ts", ...args];
const e2e = [extension, path.join(extension, "node_modules/.bin/playwright"), "test"];
const build = [root, "node", "extension/build.mjs"];
const buildGate = [root, "node", "extension/build.mjs", "--gate"];
const TEN = "two-sum,longest-substring-without-repeating-characters,container-with-most-water,3sum,maximum-subarray,best-time-to-buy-and-sell-stock,product-of-array-except-self,valid-anagram,group-anagrams,majority-element";
const TYPES = "sort-list,maximum-depth-of-binary-tree,number-of-islands,lru-cache";

const phases = {
  1: [buildGate, timing("self", "two-sum"), timing("extra", "two-sum"), timing("growth"), timing("safety")],
  2: [build, e2e],
  3: [buildGate, timing("self", TEN, "3", "phase-3")],
  4: [
    buildGate,
    [root, "uv", "run", "pipeline/validate.py", "--report", "evidence/phase-4/validator.json"],
    timing("self", TYPES, "3", "phase-4"),
    timing("random", "10", "1", "phase-4"),
  ],
  5: [[root, "node", "scripts/package.mjs"], [root, "node", "scripts/check-package.mjs"]],
};

const steps = phases[process.argv[2]];
if (!steps) throw new Error("Usage: npm run gate -- 1..5");
let failed = false;
for (const [cwd, command, ...args] of steps) {
  console.log(`\n> ${[path.basename(command), ...args].join(" ")}`);
  failed = spawnSync(command, args, { cwd, stdio: "inherit" }).status !== 0 || failed;
}
process.exit(failed ? 1 : 0);
