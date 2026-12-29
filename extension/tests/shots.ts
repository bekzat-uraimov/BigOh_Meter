/** Pictures of the real panel for the README and the Chrome Web Store: node tests/shots.ts */
import type { Page } from "@playwright/test";
import { readFile } from "node:fs/promises";
import path from "node:path";
import accepted from "./fixtures/accepted.json" with { type: "json" };
import { EXTENSION, launch } from "./gate/browser.ts";

const ROOT = path.join(EXTENSION, "..");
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
const { context } = await launch(path.join(EXTENSION, "dist"), 2);
const html = await readFile(path.join(import.meta.dirname, "e2e/fake-leetcode.html"), "utf8");

/** Submit code on the fake page and wait for the final result. */
async function result(slug: string, code: string): Promise<Page> {
  const fixture = structuredClone(accepted);
  fixture.submit.url = `/problems/${slug}/submit/`;
  fixture.submit.body.typed_code = code;
  let polls = 0;
  const page = await context.newPage();
  await page.setViewportSize({ width: 1100, height: 1200 });
  await page.route(/^https?:/, (route) => {
    const url = new URL(route.request().url());
    if (route.request().isNavigationRequest()) return route.fulfill({ contentType: "text/html", body: html });
    if (url.pathname === fixture.submit.url) return route.fulfill({ json: fixture.submit.response });
    if (url.pathname === fixture.check.url) return route.fulfill({ json: fixture.check.responses[polls++] });
    return route.fulfill({ status: 404, body: "" });
  });
  await page.goto(`https://leetcode.com/problems/${slug}/`);
  // The panel's round corners show the page, so make it the color of the panel.
  await page.evaluate((f) => {
    Object.assign(window, { fixture: f });
    document.head.insertAdjacentHTML("beforeend", "<style>html, body { background: #0f141d !important } main { opacity: 0 }</style>");
    document.getElementById("submit")!.click();
  }, fixture);
  await page.locator("section[data-state=result]").waitFor({ timeout: 60_000 });
  await page.waitForTimeout(1200);
  return page;
}

const shoot = async (page: Page, file?: string) =>
  (await page.locator("section[data-state=result]").screenshot({ path: file && path.join(ROOT, file) })).toString("base64");

/** One store picture: a line of text and the panel. */
async function poster(name: string, width: number, height: number, title: string, text: string, panel: string, panelWidth: number): Promise<void> {
  const page = await context.newPage();
  await page.setViewportSize({ width, height });
  await page.setContent(`<style>
    body { margin: 0; height: ${height}px; display: flex; align-items: center; justify-content: center; gap: 56px; box-sizing: border-box; padding: 0 56px;
      background: linear-gradient(150deg, #5cb3ff, #2468cf); color: #fff; font-family: ui-monospace, "SF Mono", Menlo, monospace; }
    div { flex: 1; } h1 { margin: 0 0 18px; font-size: 42px; line-height: 1.2; text-wrap: balance; } p { margin: 0; font-size: 19px; line-height: 1.5; text-wrap: pretty; }
    img { width: ${panelWidth}px; border-radius: 14px; box-shadow: 0 30px 70px -20px rgb(5 20 60 / .7); }
  </style><div><h1>${title}</h1><p>${text}</p></div><img src="data:image/png;base64,${panel}">`);
  // The store wants exact pixel sizes, so scale back down.
  await page.screenshot({ path: path.join(ROOT, "store", `${name}.png`), scale: "css" });
  await page.close();
}

const fast = await result("two-sum", accepted.submit.body.typed_code);
const fastPanel = await shoot(fast, "docs/images/fast.png");
await poster("screenshot-1", 1280, 800, "How fast is your Python, really?", "Submit on LeetCode. Your code runs next to a fast and a slow solution, in your own browser.", fastPanel, 580);
await fast.setViewportSize({ width: 1100, height: 600 });
await fast.locator("section").getByRole("button", { name: "full report" }).click();
await fast.locator(".page").evaluate((page) => page.scrollIntoView());
await fast.waitForTimeout(900);
await poster("screenshot-4", 1280, 800, "The details, when you want them", "See how your time and memory grow with the input.", await shoot(fast), 470);

const slow = await result("maximum-subarray", SLOW);
const slowPanel = await shoot(slow, "docs/images/slow.png");
await poster("screenshot-2", 1280, 800, "Find out when there is a faster way", "A small cloud on the line shows where your code stands.", slowPanel, 580);
await slow.locator("section").getByRole("button", { name: "see our best" }).click();
await slow.waitForTimeout(900);
await poster("screenshot-3", 1280, 800, "Learn from the best one", "Read both solutions side by side.", await shoot(slow), 740);

const promo = await context.newPage();
await promo.setViewportSize({ width: 440, height: 280 });
const cloud = (await readFile(path.join(EXTENSION, "cloud/happy-still.webp"))).toString("base64");
await promo.setContent(`<style>body { margin: 0; height: 280px; display: grid; place-content: center; justify-items: center; background: linear-gradient(150deg, #5cb3ff, #2468cf); color: #fff;
  font: 700 34px ui-monospace, "SF Mono", Menlo, monospace; } img { width: 210px; height: 180px; object-fit: cover; }</style><img src="data:image/webp;base64,${cloud}">BigOh Meter`);
await promo.screenshot({ path: path.join(ROOT, "store/promo-440x280.png"), scale: "css" });
await context.close();
