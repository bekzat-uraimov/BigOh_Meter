/** The moving picture in the README: npm run demo. Needs ffmpeg. Plays at 1.6x speed. */
import { execFileSync } from "node:child_process";
import { mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import accepted from "./fixtures/accepted.json" with { type: "json" };
import { EXTENSION, launch } from "./gate/browser.ts";

const out = await mkdtemp(path.join(tmpdir(), "bigoh-demo-"));
const SLOW = `class Solution:
    def maxSubArray(self, nums):
        best = nums[0]
        for i in range(len(nums)):
            total = 0
            for x in nums[i:]:
                total = total + x
                best = max(best, total)
        return best
`;
const FAST = `class Solution:
    def maxSubArray(self, nums):
        best = total = nums[0]
        for x in nums[1:]:
            total = max(x, total + x)
            best = max(best, total)
        return best
`;
const { context } = await launch(path.join(EXTENSION, "dist"), 2);
const html = await readFile(path.join(import.meta.dirname, "e2e/fake-leetcode.html"), "utf8");
const list: string[] = [];
let n = 0;

for (const code of [SLOW, FAST]) {
  const fixture = structuredClone(accepted);
  fixture.submit.url = "/problems/maximum-subarray/submit/";
  fixture.submit.body.typed_code = code;
  let polls = 0;
  const page = await context.newPage();
  await page.setViewportSize({ width: 440, height: 400 });
  await page.route(/^https?:/, (route) => {
    const url = new URL(route.request().url());
    if (route.request().isNavigationRequest()) return route.fulfill({ contentType: "text/html", body: html });
    if (url.pathname === fixture.submit.url) return route.fulfill({ json: fixture.submit.response });
    if (url.pathname === fixture.check.url) return route.fulfill({ json: fixture.check.responses[polls++] });
    return route.fulfill({ status: 404, body: "" });
  });
  await page.goto("https://leetcode.com/problems/maximum-subarray/");
  await page.evaluate((f) => {
    Object.assign(window, { fixture: f });
    document.head.insertAdjacentHTML("beforeend", "<style>html, body { background: #0f141d !important } main { opacity: 0 }</style>");
    document.getElementById("submit")!.click();
  }, fixture);
  await page.locator("section[data-state]").first().waitFor();
  let done = 0;
  let last = Date.now();
  while (!done || Date.now() - done < 4000) {
    const file = `${String(n++).padStart(4, "0")}.png`;
    await page.screenshot({ path: path.join(out, file) });
    const now = Date.now();
    list.push(`file '${file}'`, `duration ${((now - last) / 1000).toFixed(3)}`);
    last = now;
    if (!done && (await page.locator("section[data-state=result]").count())) done = now;
    if (n > 600) throw new Error("no result");
  }
  await page.close();
}
await writeFile(path.join(out, "list.txt"), list.join("\n"));
await context.close();
execFileSync("ffmpeg", [
  "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", path.join(out, "list.txt"),
  "-vf", "setpts=PTS/1.6,fps=10,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
  "-loop", "0", path.join(EXTENSION, "../docs/images/demo.gif"),
]);
await rm(out, { recursive: true });
