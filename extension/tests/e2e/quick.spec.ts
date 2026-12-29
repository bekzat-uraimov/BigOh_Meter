import wrong from "../fixtures/wrong-answer.json" with { type: "json" };
import { expect, submission, test, type Fixture } from "./helpers";

test("a wrong answer never shows a speed result", async ({ site }) => {
  await site.submit(wrong as unknown as Fixture);
  await expect(site.page.locator("#result")).toHaveText("Wrong Answer");
  await expect(site.panel).toContainText("Not accepted yet");
  await site.page.waitForTimeout(3000);
  await expect(site.panel).toContainText("Not accepted yet");
  await expect(site.bars).toHaveCount(0);
  await site.panel.screenshot({ path: "test-results/rejected.png" });
});

test("the Run button never starts a benchmark", async ({ site }) => {
  await site.submit(wrong as unknown as Fixture, "run");
  await expect(site.page.locator("#result")).toHaveText("Accepted");
  await site.page.waitForTimeout(1500);
  await expect(site.panel).toBeHidden();
});

test("an error shows before LeetCode answers", async ({ site }) => {
  site.hold(true);
  await site.submit(submission("two-sum", "class Solution:\n    def twoSum(self, nums, target): return nums[len(nums)]"));
  await expect(site.panel).toContainText("Your code hit an error", { timeout: 20_000 });
  await expect(site.panel).toContainText("IndexError");
  await expect(site.page.locator("#result")).toHaveText("Judging");
});

test("a different answer waits for the verdict", async ({ site }) => {
  site.hold(true);
  await site.submit(submission("two-sum", "class Solution:\n    def twoSum(self, nums, target): return [0, 0]"));
  await expect(site.panel).toContainText("Waiting for LeetCode", { timeout: 20_000 });
  site.hold(false);
  await expect(site.panel).toContainText("most likely a mistake in our benchmark");
});

test("a refused submission closes the panel", async ({ site }) => {
  await site.page.route("**/submit/", (route) => route.fulfill({ status: 429, json: {} }));
  await site.submit(submission("two-sum", "class Solution: pass"));
  await expect.poll(() => site.page.evaluate(() => document.querySelector("html > div") !== null)).toBe(true);
  await expect(site.panel).toBeHidden();
});

test("other languages are named and not measured", async ({ site }) => {
  await site.submit(submission("two-sum", "class Solution {}", 5, "java"));
  await expect(site.panel).toContainText("only measures Python 3");
  await expect(site.panel).toContainText("java");
});

test("a problem without a pack says so", async ({ site }) => {
  await site.submit(submission("a-problem-we-do-not-have", "class Solution: pass"));
  await expect(site.panel).toContainText("No benchmark for this problem yet");
});

test("our mistake is worded as our mistake", async ({ site }) => {
  await site.submit(submission("two-sum", "class Solution:\n    def twoSum(self, nums, target): return [0, 0]"));
  await expect(site.panel).toContainText("most likely a mistake in our benchmark", { timeout: 20_000 });
  await expect(site.panel.getByRole("button", { name: "Copy details" })).toBeVisible();
});

test("a failed import shows the error as text", async ({ site }) => {
  await site.submit(submission("two-sum", "raise ValueError('<img src=x onerror=alert(1)>')"));
  await expect(site.panel).toContainText("<img src=x onerror=alert(1)>", { timeout: 20_000 });
  await expect(site.panel.locator("img[onerror]")).toHaveCount(0);
});

test("a response in a new shape is reported", async ({ site }) => {
  const f = submission("two-sum", "x");
  f.submit.response = { renamed: 1 } as never;
  await site.submit(f);
  await expect(site.panel).toContainText("Could not read this submission");
});

test("Python cannot reach the browser or the network", async ({ site }) => {
  const probe = `
found = []
for name in ("js", "pyodide_js", "pyodide.code", "pyodide.http"):
    try:
        __import__(name)
        found.append(name)
    except ImportError:
        pass
raise ValueError("reachable: " + repr(found))
`;
  await site.submit(submission("two-sum", probe));
  await expect(site.panel).toContainText("reachable: []", { timeout: 20_000 });
});

test("a page left open while the extension reloads asks for a refresh", async ({ site }) => {
  const worker = site.page.context().serviceWorkers()[0]!;
  await worker.evaluate(() => chrome.runtime.reload()).catch(() => {});
  await site.page.waitForTimeout(1500);
  await site.submit(submission("two-sum", "class Solution: pass"));
  await expect(site.panel).toContainText("Refresh this page");
});
