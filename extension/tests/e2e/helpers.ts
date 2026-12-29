import { expect, test as base, type Locator, type Page } from "@playwright/test";
import { readFile } from "node:fs/promises";
import path from "node:path";
import accepted from "../fixtures/accepted.json" with { type: "json" };
import runFixture from "../fixtures/run.json" with { type: "json" };
import { EXTENSION, launch } from "../gate/browser";

export type Fixture = Omit<typeof accepted, "check"> & { check: { method: string; url: string; responses: object[] } };

export const pack = (slug: string, id: string) => readFile(path.join(EXTENSION, "../packs", slug, "solutions/python", `${id}.py`), "utf8");

/** An accepted submission of other code, or to another problem, in the captured shape. */
export function submission(slug: string, code: string, id = 1000000009, lang = "python3"): Fixture {
  const f = structuredClone(accepted) as Fixture;
  f.submit.url = `/problems/${slug}/submit/`;
  f.submit.body.typed_code = code;
  f.submit.body.lang = lang;
  f.submit.response.submission_id = id;
  f.check.url = `/submissions/detail/${id}/v2/check/`;
  Object.assign(f.check.responses.at(-1)!, { submission_id: String(id), lang });
  return f;
}

/** Stricter than any real page, so nothing we add may depend on what the page allows. */
const STRICT = "default-src 'none'; connect-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'";

interface Site {
  page: Page;
  /** Every request the browser made, apart from the extension's own files. */
  requests: string[];
  /** While set, LeetCode answers PENDING. */
  hold(on: boolean): void;
  submit(fixture: Fixture, button?: "submit" | "run"): Promise<void>;
  panel: Locator;
  bars: Locator;
  /** Wait for the final result, not the early one. */
  finished(): Promise<void>;
  /** Fastest first. */
  names(): Promise<string[]>;
}

export const test = base.extend<{ site: Site }>({
  site: async ({}, use) => {
    const { context } = await launch(process.env.EXTENSION_DIR ?? path.join(EXTENSION, "dist"));
    const html = await readFile(path.join(import.meta.dirname, "fake-leetcode.html"), "utf8");
    const requests: string[] = [];
    let current: Fixture[] = [];
    let polls = 0;
    let holding = false;
    // Nothing here reaches the real site: every request to it is answered locally.
    await context.route(/^https?:/, async (route) => {
      const url = new URL(route.request().url());
      requests.push(`${route.request().method()} ${url.pathname}`);
      if (url.hostname !== "leetcode.com") return route.abort();
      if (route.request().isNavigationRequest()) return route.fulfill({ contentType: "text/html", body: html, headers: { "content-security-policy": STRICT } });
      for (const f of current) {
        if (url.pathname === f.submit.url) {
          polls = 0;
          return route.fulfill({ json: f.submit.response });
        }
        if (url.pathname === f.check.url && holding) {
          await new Promise((resolve) => setTimeout(resolve, 100));
          return route.fulfill({ json: { state: "PENDING" } });
        }
        if (url.pathname === f.check.url) return route.fulfill({ json: f.check.responses[polls++] });
      }
      return route.fulfill({ status: 404, body: "" });
    });
    const page = await context.newPage();
    await page.goto("https://leetcode.com/problems/two-sum/");
    const panel = page.getByRole("region", { name: "BigOh Meter" });
    const bars = panel.locator(".stops.ms");
    await use({
      page, requests, panel, bars,
      hold: (on) => void (holding = on),
      async submit(fixture, button = "submit") {
        current = [fixture, runFixture as unknown as Fixture];
        await page.evaluate(([f, r]) => Object.assign(window, { fixture: f, runFixture: r }), [fixture, runFixture] as const);
        await page.click(`#${button}`);
      },
      finished: () => expect(panel).toHaveAttribute("data-state", "result", { timeout: 40_000 }),
      names: () => bars.locator(".stop-dot").evaluateAll((dots) => dots.map((d) => d.getAttribute("aria-label")!.split(",")[0]!)),
    });
    await context.close();
  },
});

export { expect };
