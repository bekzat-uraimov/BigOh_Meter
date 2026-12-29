/**
 * Timing gates, run in real Chromium with the built extension, one benchmark at a time.
 *
 *   node tests/gate/gate.ts self two-sum 20      the same code against itself
 *   node tests/gate/gate.ts extra two-sum 20     20% extra work must be called slower
 *   node tests/gate/gate.ts growth               growth and memory words
 *   node tests/gate/gate.ts safety               changed input, endless loop, deep recursion
 *   node tests/gate/gate.ts random 10            self-comparison on packs picked with a fixed seed
 *   node tests/gate/gate.ts all                  every pack once, with its own fast solution
 *   node tests/gate/gate.ts smoke                every pack runs in the browser, four at a time, no timing
 *
 * Every run is printed and saved, not only the good ones.
 */
import { createHash } from "node:crypto";
import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import type { Page } from "@playwright/test";
import type { PanelState, Report, Row } from "../../src/types.ts";
import { EXTENSION, gatePage } from "./browser.ts";

type Result = PanelState & { seconds: number };
const lines: string[] = [];
let failed = false;

function say(text: string): void {
  console.log(text);
  lines.push(text);
}

function check(ok: boolean, text: string): void {
  failed ||= !ok;
  say(`${ok ? "PASS" : "FAIL"} ${text}`);
}

const bench = (page: Page, slug: string, code: string): Promise<Result> =>
  page.evaluate(([s, c]) => window.bench(s!, c!), [slug, code]);
const source = (page: Page, slug: string, id: string) => page.evaluate(([s, i]) => window.source(s!, i!), [slug, id]);

function reportOf(result: Result): Report {
  if (result.kind !== "result") throw new Error(JSON.stringify(result));
  return result.report;
}
const row = (report: Report, id: string): Row => report.rows.find((r) => r.id === id)!;

async function repeat(page: Page, slug: string, runs: number, code: string, want: "same" | "slower", need: number) {
  let good = 0;
  for (let i = 1; i <= runs; i++) {
    const result = await bench(page, slug, code);
    const v = row(reportOf(result), "fast").versus!;
    if (v.verdict === want) good++;
    say(`${slug} run ${i}: ${v.verdict} ${v.ratio.toFixed(3)} [${v.low.toFixed(3)}, ${v.high.toFixed(3)}] ${result.seconds.toFixed(1)}s`);
  }
  check(good >= need, `${slug}: ${good} of ${runs} runs say "${want}", need ${need}`);
}

/** Run the whole method again on the first fifth of the input. The answer stays the original one. */
const EXTRA: Record<string, (code: string) => string> = {
  "two-sum": (code) => code.replace("class Solution", "class Base") + `
class Solution:
    def twoSum(self, nums, target):
        Base().twoSum(nums[:len(nums) // 5], -1)
        return Base().twoSum(nums, target)
`,
  "maximum-subarray": (code) => code.replace("class Solution", "class Base") + `
class Solution:
    def maxSubArray(self, nums):
        Base().maxSubArray(nums[:len(nums) // 5])
        return Base().maxSubArray(nums)
`,
};

const IN_LIST = `class Solution:
    def twoSum(self, nums, target):
        seen = []
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen.index(target - x), i]
            seen.append(x)
`;

const SORTS_FIRST = `class Solution:
    def maxSubArray(self, nums):
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        nums.sort()
        return best
`;
const SORTS_COPY = SORTS_FIRST.replace("nums.sort()", "sorted(nums)");

const ENDLESS = `class Solution:
    def twoSum(self, nums, target):
        while len(nums) > 200:
            pass
        d = {}
        for i, x in enumerate(nums):
            if target - x in d: return [d[target - x], i]
            d[x] = i
`;

const CACHED = `class Solution:
    def rob(self, nums):
        @cache
        def go(i):
            return 0 if i >= len(nums) else max(go(i + 1), nums[i] + go(i + 2))
        return go(0)
`;

const DEEP_CACHED = `class Solution:
    def canJump(self, nums):
        @cache
        def go(i):
            if i >= len(nums) - 1: return True
            return any(go(j) for j in range(i + 1, min(i + 2, i + nums[i] + 1)))
        far = 0
        for i, x in enumerate(nums):
            if i > far: return False
            far = max(far, i + x)
        go(0)
        return True
`;

async function growth(page: Page): Promise<void> {
  const report = reportOf(await bench(page, "two-sum", IN_LIST));
  const [you, fast, slow] = ["you", "fast", "slow"].map((id) => row(report, id)) as [Row, Row, Row];
  const e = (r: Row) => r.timeGrowth!.exponent;
  check(e(slow) >= 1.8 && e(slow) <= 2.2, `brute force time exponent ${e(slow).toFixed(3)}, need 1.8 to 2.2`);
  check(e(fast) >= 0.8 && e(fast) <= 1.2, `hash map time exponent ${e(fast).toFixed(3)}, need 0.8 to 1.2`);
  check(fast.spaceGrowth!.words === "close to linear", `hash map memory: ${fast.spaceGrowth!.words} (n^${fast.spaceGrowth!.exponent.toFixed(2)})`);
  check(slow.spaceGrowth!.words === "close to constant", `brute force memory: ${slow.spaceGrowth!.words} (n^${slow.spaceGrowth!.exponent.toFixed(2)})`);
  check(you.timeGrowth!.words === "close to quadratic", `"x in list" in a loop: ${you.timeGrowth!.words} (n^${e(you).toFixed(2)})`);
}

async function safety(page: Page): Promise<void> {
  const sorts = reportOf(await bench(page, "maximum-subarray", SORTS_FIRST));
  const copies = reportOf(await bench(page, "maximum-subarray", SORTS_COPY));
  const gap = row(sorts, "you").ms / row(copies, "you").ms;
  check(gap > 0.8 && gap < 1.25, `sorting the input in place takes ${gap.toFixed(2)}x the time of sorting a copy, need 0.8 to 1.25`);

  const endless = await bench(page, "two-sum", ENDLESS);
  const stopped = reportOf(endless).table.filter((c) => c.id === "you" && c.status === "too slow").length;
  check(stopped > 0, `endless loop above 200 numbers was stopped at ${stopped} sizes, ${endless.seconds.toFixed(1)}s in total`);
  const after = await bench(page, "two-sum", await source(page, "two-sum", "fast"));
  check(after.kind === "result", "the next benchmark still works");

  const cached = reportOf(await bench(page, "house-robber", CACHED));
  check(cached.table.every((c) => c.id !== "you" || c.status === "ok"), "@cache recursion runs at every House Robber size");
  const deep = await bench(page, "jump-game", DEEP_CACHED);
  const sizes = deep.kind === "result" ? deep.report.table.filter((c) => c.id === "you").map((c) => `${c.size} ${c.status}`) : [];
  check(deep.kind === "result", `@cache recursion on Jump Game gives a report: ${sizes.join(", ")}`);
  if (deep.kind === "result") say(`  notes: ${deep.report.notes.join(" | ")}`);
}

async function everyPack(page: Page, slugs: string[]): Promise<void> {
  let [reports, same, ordered, slowest] = [0, 0, 0, 0];
  for (const slug of slugs) {
    const result = await bench(page, slug, await source(page, slug, "fast"));
    slowest = Math.max(slowest, result.seconds);
    if (result.kind !== "result") {
      say(`${slug}: ${JSON.stringify(result).slice(0, 300)}`);
      continue;
    }
    const { report } = result;
    const [fast, slow] = [row(report, "fast"), row(report, "slow")];
    const odd = report.table.filter((c) => !["ok", "skipped"].includes(c.status)).map((c) => `${c.id}@${c.size} ${c.status}`);
    reports++;
    if (fast.versus!.verdict === "same") same++;
    if (slow.ms > fast.ms) ordered++;
    say(
      `${slug}: ${fast.versus!.verdict} ${fast.versus!.ratio.toFixed(3)}, slow/fast ${(slow.ms / fast.ms).toFixed(1)}, ` +
        `n=${report.size}, ${report.rounds} rounds, ${result.seconds.toFixed(1)}s${odd.length ? `, ${odd.join(", ")}` : ""}`,
    );
  }
  check(reports === slugs.length, `${reports} of ${slugs.length} packs give a report`);
  check(ordered === slugs.length, `${ordered} of ${slugs.length} packs rank fast before slow, as in normal Python`);
  say(`${same} of ${slugs.length} packs say "same" for their own fast solution`);
  check(slowest <= 30, `slowest report took ${slowest.toFixed(1)}s, limit 30s`);
}

async function smoke(page: Page, slugs: string[]): Promise<void> {
  const left = [...slugs];
  let good = 0;
  const lane = async () => {
    for (let slug = left.pop(); slug; slug = left.pop()) {
      const limit = new Promise<string>((resolve) => setTimeout(resolve, 60_000, "took over 60 s"));
      const result = await Promise.race([page.evaluate((s) => window.smoke(s), slug), limit]);
      if (result === "ok") good++;
      else say(`${slug}: ${result.slice(0, 300)}`);
    }
  };
  await Promise.all(Array.from({ length: 4 }, lane));
  check(good === slugs.length, `${good} of ${slugs.length} packs run in the browser`);
}

const [mode, slugs = "two-sum", count = "20", folder = "phase-1"] = process.argv.slice(2);
const { page, context } = await gatePage();

/** The same picks every time: order packs by a hash of their name. */
async function pick(n: number): Promise<string[]> {
  const all = await page.evaluate(async () => (await (await fetch("packs/index.json")).json()) as string[]);
  const hash = (s: string) => createHash("sha256").update(`seed 1 ${s}`).digest("hex");
  return all.sort((a, b) => (hash(a) < hash(b) ? -1 : 1)).slice(0, n);
}
say(`${new Date().toISOString()} ${mode} ${slugs} ${mode === "self" || mode === "extra" ? count : ""}`);
try {
  const runs = Number(count);
  for (const slug of slugs.split(",")) {
    if (mode === "self") await repeat(page, slug, runs, await source(page, slug, "fast"), "same", Math.ceil(runs * 0.95));
    if (mode === "extra") await repeat(page, slug, runs, EXTRA[slug]!(await source(page, slug, "fast")), "slower", Math.ceil(runs * 0.9));
  }
  if (mode === "random") {
    for (const slug of await pick(Number(slugs))) await repeat(page, slug, 1, await source(page, slug, "fast"), "same", 1);
  }
  if (mode === "all") await everyPack(page, slugs === "two-sum" ? await pick(Infinity) : slugs.split(","));
  if (mode === "smoke") await smoke(page, slugs === "two-sum" ? await pick(Infinity) : slugs.split(","));
  if (mode === "growth") await growth(page);
  if (mode === "safety") await safety(page);
} finally {
  await context.close();
  const out = path.join(EXTENSION, "../evidence", folder);
  await mkdir(out, { recursive: true });
  await writeFile(path.join(out, `${mode}.txt`), lines.join("\n") + "\n");
}
process.exit(failed ? 1 : 0);
