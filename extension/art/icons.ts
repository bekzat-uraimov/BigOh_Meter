/** Draws the extension icons, a cloud in the sky: node art/icons.ts */
import { chromium } from "@playwright/test";
import path from "node:path";
import { cloudScript } from "./script.ts";

declare const Cloud: typeof import("../src/cloud.ts");

const browser = await chromium.launch({ channel: "chromium" });
const page = await browser.newPage();
await page.addScriptTag({ content: await cloudScript() });
const cloud = await page.evaluate(() => {
  const c = Cloud.makeCloud(1024)!;
  // Turned to the front. The thought bubbles are cut away below.
  c.draw("think", 0, { x: 0, y: 0, lookX: 0, lookY: 0.5, press: 0, wobble: 0 });
  return c.canvas.toDataURL();
});
for (const size of [16, 48, 128]) {
  // The store wants a 96 pixel square with clear space around it. In the toolbar the small ones need every pixel.
  const edge = size === 128 ? 12.5 : 0;
  await page.setViewportSize({ width: size, height: size });
  await page.setContent(`<style>
    body { margin: 0; width: ${size}px; height: ${size}px; }
    div { position: absolute; inset: ${edge}%; overflow: hidden; border-radius: 22%; background: linear-gradient(#5cb3ff, #2f7fe8); }
    img { position: absolute; width: 146%; left: -20%; top: -24%; clip-path: polygon(0 0, 66% 0, 66% 34%, 100% 40%, 100% 79%, 0 79%); }
  </style><div><img src="${cloud}"></div>`);
  await page.screenshot({ path: path.join(import.meta.dirname, `../icons/${size}.png`), omitBackground: true });
}
await browser.close();
