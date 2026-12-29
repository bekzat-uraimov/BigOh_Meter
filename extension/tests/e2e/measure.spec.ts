import accepted from "../fixtures/accepted.json" with { type: "json" };
import { expect, pack, submission, test, type Fixture } from "./helpers";

test("an accepted submission becomes a report", async ({ site }) => {
  await site.submit(accepted as Fixture);
  await site.finished();
  await expect(site.page.locator("#result")).toHaveText("Accepted");
  expect(site.page.url()).toContain("/submissions/1000000001/");
  await expect(site.panel.getByRole("status")).toHaveText("Yay! As fast as our best");
  expect(site.requests).toEqual([
    "GET /problems/two-sum/", "POST /problems/two-sum/submit/",
    ...Array(4).fill("GET /submissions/detail/1000000001/v2/check/"),
  ]);

  // The page forbids all images, and the cloud still shows.
  expect(await site.panel.locator("img").evaluate((i: HTMLImageElement) => i.complete && i.naturalWidth)).toBe(320);

  await site.bars.getByRole("button").last().focus();
  await site.page.keyboard.press("Enter");
  await expect(site.panel.getByText("Try every pair. Time O(n\u00b2), memory O(1).")).toBeVisible();
  await site.page.waitForTimeout(900); // The lines finish drawing.
  await site.panel.screenshot({ path: "test-results/code.png" });
  await expect(site.panel.locator("pre").first()).toContainText("seen = {}");
});

test("moving to another problem without a reload uses the new problem", async ({ site }) => {
  await site.submit(accepted as Fixture);
  await site.finished();
  await site.page.evaluate(() => history.pushState({}, "", "/problems/maximum-subarray/"));
  await site.submit(submission("maximum-subarray", await pack("maximum-subarray", "fast")));
  await expect(site.panel).toContainText("Kadane on a copy", { timeout: 40_000 });
});

const KADANE = (extra: string) => `class Solution:
    def maxSubArray(self, nums):
        ${extra}
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        return best
`;
const COUNTING = `class Solution:
    def isAnagram(self, s, t):
        return len(s) == len(t) and all(s.count(c) == t.count(c) for c in set(s))
`;
const CASES: [name: string, slug: string, code: string, place: number, mood: string][] = [
  ["in the middle", "maximum-subarray", KADANE("for _ in range(4): sum(x * x for x in nums)"), 1, "good"],
  ["fastest", "valid-anagram", COUNTING, 0, "good"],
  ["slowest", "maximum-subarray", KADANE("for i in range(3 * len(nums)): sum(x for x in nums)"), 2, "bad"],
];
for (const [name, slug, code, place, mood] of CASES) {
  test(`result with the user ${name}`, async ({ site }) => {
    await site.submit(submission(slug, code));
    await site.finished();
    expect((await site.names())[place]).toBe("Your code");
    await expect(site.panel).toHaveAttribute("data-mood", mood);
    // Nearer to our best than to the slow one is good news, with a small note on what is left.
    if (place === 1) await expect(site.panel).toContainText(/Yay! That's fast.* faster than "Sum from every start".*You can do even better: our best is .*x faster\./);
    if (place === 2) await expect(site.panel).toContainText("There's a faster way");
    await site.page.waitForTimeout(900);
    await site.panel.screenshot({ path: `test-results/result-${name.replaceAll(" ", "-")}.png` });
  });
}

test("measuring starts at Submit, and a first result comes before the final one", async ({ site }) => {
  site.hold(true);
  await site.submit(accepted as Fixture);
  await expect(site.panel).toContainText("Measuring your code", { timeout: 20_000 });
  await site.panel.screenshot({ path: "test-results/measuring.png" });
  await expect(site.page.locator("#result")).toHaveText("Judging");
  await expect(site.bars).toHaveCount(0);
  site.hold(false);
  await expect(site.panel).toHaveAttribute("data-state", "early", { timeout: 20_000 });
  await expect(site.panel).toContainText("still measuring");
  await site.panel.screenshot({ path: "test-results/early.png" });
  await site.bars.getByRole("button").last().click();
  await site.finished();
  await expect(site.panel).not.toContainText("still measuring");
  await expect(site.panel.locator(".pair")).toBeVisible();
});

test("cancel, run again, collapse, and automatic runs off", async ({ site }) => {
  await site.submit(accepted as Fixture);
  await site.panel.getByRole("button", { name: "Cancel" }).click();
  await expect(site.panel).toContainText("Benchmark cancelled");
  await site.panel.getByRole("button", { name: "Run again" }).click();
  await site.finished();

  await site.panel.getByRole("button", { name: "hide" }).click();
  await expect(site.bars).toBeHidden();
  await site.panel.screenshot({ path: "test-results/folded.png" });
  await site.panel.getByRole("button", { name: "show" }).click();
  await site.panel.getByRole("button", { name: "memory" }).click();
  await expect(site.panel.locator(".stops.bytes")).toBeVisible();
  await site.panel.screenshot({ path: "test-results/memory.png" });
  await site.panel.getByRole("button", { name: "full report" }).click();
  await expect(site.panel.locator(".stops.bytes")).toHaveCount(0);
  await expect(site.panel.locator(".chart")).toHaveCount(2); // Time and memory.
  await expect(site.panel.locator(".key").first().locator("li")).toHaveCount(3);
  await expect(site.panel.locator("tbody").first().locator("tr")).toHaveCount(3);
  await site.panel.screenshot({ path: "test-results/report.png" });
  await site.panel.getByLabel("Measure when I submit").uncheck();
  await site.submit(submission("two-sum", accepted.submit.body.typed_code, 77));
  await expect(site.panel).toContainText("Ready to measure");
  await site.panel.getByRole("button", { name: "Run benchmark" }).click();
  await expect(site.panel).toContainText(/Getting ready|Measuring/);
});

test("the cloud comes alive under the pointer, and only after measuring", async ({ site }) => {
  await site.submit(accepted as Fixture);
  const pet = site.panel.locator(".pet");
  await pet.hover();
  await expect(site.panel).toHaveAttribute("data-state", "running");
  await expect(pet.locator("canvas")).toHaveCount(0);
  await site.finished();
  await site.page.mouse.move(10, 10);

  await pet.hover();
  await expect(pet.locator("canvas")).toBeVisible();
  const still = await pet.screenshot();
  await site.page.mouse.down();
  await site.page.waitForTimeout(350);
  await site.panel.screenshot({ path: "test-results/pressed.png" });
  expect(Buffer.compare(still, await pet.screenshot())).not.toBe(0);
  await site.page.mouse.up();
  await site.page.mouse.move(10, 10);
  await expect(pet.locator("canvas")).toBeHidden();
});

test("everything stops soon after the result, and the next run still works", async ({ site }) => {
  const worker = site.page.context().serviceWorkers()[0]!;
  const open = () => worker.evaluate(() => chrome.offscreen.hasDocument());
  await site.submit(accepted as Fixture);
  await site.finished();
  await expect(site.panel.locator(".pet img")).toHaveAttribute("src", /happy-still\.webp$/, { timeout: 8000 });
  await expect.poll(() => site.page.evaluate(() => document.getAnimations().length)).toBe(0);
  expect(await open()).toBe(true);
  await expect.poll(open, { timeout: 30_000 }).toBe(false);

  await site.submit(submission("two-sum", accepted.submit.body.typed_code, 78));
  await expect(site.panel).toContainText("Measuring your code", { timeout: 20_000 });
  await site.finished();
});
