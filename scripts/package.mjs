// Builds the Chrome Web Store zip into store/.
import { execFileSync } from "node:child_process";
import { readFileSync, rmSync } from "node:fs";
import path from "node:path";

const root = path.join(import.meta.dirname, "..");
execFileSync("node", ["extension/build.mjs"], { cwd: root, stdio: "inherit" });
const { version } = JSON.parse(readFileSync(path.join(root, "extension/package.json"), "utf8"));
const zip = path.join(root, "store", `bigoh-meter-${version}.zip`);
rmSync(zip, { force: true });
execFileSync("zip", ["-qrX", zip, "."], { cwd: path.join(root, "extension/dist") });
console.log(`wrote ${path.relative(root, zip)}`);
