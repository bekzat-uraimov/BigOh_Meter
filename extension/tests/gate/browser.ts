import { chromium, type BrowserContext, type Page } from "@playwright/test";
import { mkdtemp } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";

export const EXTENSION = path.resolve(import.meta.dirname, "../..");

/** Playwright's own Chromium with only our extension, in a new empty profile. */
export async function launch(folder: string, deviceScaleFactor = 1): Promise<{ context: BrowserContext; id: string }> {
  const profile = await mkdtemp(path.join(tmpdir(), "bigoh-meter-"));
  const context = await chromium.launchPersistentContext(profile, {
    channel: "chromium",
    deviceScaleFactor,
    args: [`--disable-extensions-except=${folder}`, `--load-extension=${folder}`],
  });
  const worker = context.serviceWorkers()[0] ?? (await context.waitForEvent("serviceworker"));
  return { context, id: worker.url().split("/")[2]! };
}

export async function gatePage(): Promise<{ page: Page; context: BrowserContext }> {
  const { context, id } = await launch(path.join(EXTENSION, "dist-gate"));
  const page = await context.newPage();
  await page.goto(`chrome-extension://${id}/gate.html`);
  return { page, context };
}
