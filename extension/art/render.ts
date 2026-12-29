/**
 * Renders the cloud into cloud/*.webp: node art/render.ts (needs img2webp from libwebp).
 * The panel plays these files. Drawing 3D live would compete with the code being timed.
 */
import { chromium } from "@playwright/test";
import { execFile } from "node:child_process";
import { mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { promisify } from "node:util";
import { cloudScript } from "./script.ts";

const run = promisify(execFile);
const jobs: Promise<unknown>[] = [];

const SIZE = 320;
// The one that plays during measuring has the fewest frames per second.
const MOODS = [
  { name: "happy", seconds: 1.8, fps: 24 },
  { name: "think", seconds: 3.6, fps: 10 },
  { name: "worried", seconds: 3, fps: 15 },
  { name: "sleep", seconds: 3.6, fps: 12 },
] as const;

declare const Cloud: typeof import("../src/cloud.ts");

const browser = await chromium.launch({ channel: "chromium" });
const page = await browser.newPage();
await page.addScriptTag({ content: await cloudScript() });
const temp = mkdtempSync(path.join(tmpdir(), "cloud-"));
for (const { name, seconds, fps } of MOODS) {
  const count = Math.round(seconds * fps);
  const frames = await page.evaluate(([mood, n, size]) => {
    const cloud = Cloud.makeCloud(size)!;
    return Array.from({ length: n }, (_, i) => {
      cloud.draw(mood, i / n);
      return cloud.canvas.toDataURL("image/png").split(",")[1]!;
    });
  }, [name, count, SIZE] as const);
  const files = frames.map((data, i) => {
    const file = path.join(temp, `${name}-${String(i).padStart(3, "0")}.png`);
    writeFileSync(file, Buffer.from(data, "base64"));
    return file;
  });
  const out = (file: string) => path.join(import.meta.dirname, "../cloud", file);
  const lossy = ["-lossy", "-q", "80", "-m", "4"];
  jobs.push(run("img2webp", ["-loop", "0", "-d", String(Math.round(1000 / fps)), ...lossy, ...files, "-o", out(`${name}.webp`)]));
  // Shown instead when the user asks their system for less motion.
  jobs.push(run("img2webp", [...lossy, files[Math.floor(count / 5)]!, "-o", out(`${name}-still.webp`)]));
}
await Promise.all(jobs);
await browser.close();
