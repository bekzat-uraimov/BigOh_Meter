// Unpacks the store zip, checks what is inside, and runs one benchmark from it in a new profile.
import { execFileSync, spawnSync } from "node:child_process";
import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";

const root = path.join(import.meta.dirname, "..");
const store = path.join(root, "store");
const zip = path.join(store, readdirSync(store).filter((f) => f.endsWith(".zip")).sort().at(-1));
const out = path.join(root, ".tmp/package");
rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });
execFileSync("unzip", ["-q", zip, "-d", out]);

const files = readdirSync(out, { recursive: true, withFileTypes: true })
  .filter((f) => f.isFile())
  .map((f) => path.relative(out, path.join(f.parentPath, f.name)));
const allowed = /^((background|content|offscreen|page-hook|bench\.worker)\.js|manifest\.json|offscreen\.html|packs\/[a-z0-9-]+\.json|icons\/\d+\.png|cloud\/[a-z-]+\.webp|licenses\/[\w.-]+\.txt|python\/(harness|prelude)\.py|vendor\/pyodide\/[\w.-]+)$/;
const secret = /(LEETCODE_SESSION|csrftoken|BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{20}|sk-ant-)/;
const bad = files.filter((f) => !allowed.test(f) || f.endsWith(".map"));
const leaks = files.filter((f) => /\.(js|json|py|html)$/.test(f) && secret.test(readFileSync(path.join(out, f), "utf8")));

const lines = [
  `${files.length} files, ${(readFileSync(zip).length / 1e6).toFixed(1)} MB`,
  `${bad.length ? "FAIL" : "PASS"} only expected files${bad.length ? `: ${bad}` : ", no tests or source maps"}`,
  `${leaks.length ? "FAIL" : "PASS"} no secrets${leaks.length ? `: ${leaks}` : ""}`,
];
const extension = path.join(root, "extension");
const run = spawnSync(path.join(extension, "node_modules/.bin/playwright"), ["test", "-g", "becomes a report"], {
  cwd: extension,
  env: { ...process.env, EXTENSION_DIR: out },
  encoding: "utf8",
});
lines.push(`${run.status === 0 ? "PASS" : "FAIL"} the zip produces a report in a new profile`);
if (run.status !== 0) lines.push(run.stdout);
console.log(lines.join("\n"));
mkdirSync(path.join(root, "evidence/phase-5"), { recursive: true });
writeFileSync(path.join(root, "evidence/phase-5/package.txt"), `${lines.join("\n")}\n`);
process.exit(bad.length || leaks.length || run.status !== 0 ? 1 : 0);
