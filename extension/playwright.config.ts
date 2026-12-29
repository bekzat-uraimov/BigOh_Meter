import { defineConfig } from "@playwright/test";

// Quick tests only look at messages, so they run side by side. Measuring tests need the
// computer to themselves, so they start after the quick ones and run one at a time.
export default defineConfig({
  testDir: "tests/e2e",
  timeout: 60_000,
  maxFailures: 3,
  reporter: "list",
  projects: [
    { name: "quick", testMatch: "quick.spec.ts", fullyParallel: true, workers: 4 },
    { name: "measure", testMatch: "measure.spec.ts", workers: 1, dependencies: ["quick"] },
  ],
});
