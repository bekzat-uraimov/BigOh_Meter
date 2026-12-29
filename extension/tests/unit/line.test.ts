import { expect, test } from "vitest";
import { layout, measuredOrder, stops, wrap, type Stop } from "../../src/line";
import { USER, type Report } from "../../src/types";

const WIDTH = 354;

function items(mine: number, ...others: [value: number, same?: boolean][]): Stop[] {
  return [
    { id: USER, value: mine, same: false, names: 1, lines: ["Your code", "123 µs", "~quadratic"] },
    ...others.map(([value, same = false], i) => ({ id: `r${i}`, value, same, names: 2, lines: [...wrap("Largest three, smallest two"), "123 µs", "O(n log n)"] })),
  ].sort((a, b) => a.value - b.value);
}

test.each([
  ["user in the middle", items(3, [1], [40])],
  ["user fastest", items(1, [3], [40])],
  ["user slowest", items(50, [1], [2])],
  ["about the same", items(1, [1.01, true], [40])],
  ["everything the same", items(1, [1.01, true], [0.99, true])],
  ["both slow", items(39, [1], [40, true])],
])("labels stay inside and never overlap: %s", (_, input) => {
  const labels = layout(input, WIDTH);

  for (const l of labels) {
    expect(l.x - l.width / 2).toBeGreaterThanOrEqual(-0.01);
    expect(l.x + l.width / 2).toBeLessThanOrEqual(WIDTH + 0.01);
    expect(l.dot).toBeGreaterThanOrEqual(9.99);
    expect(l.dot).toBeLessThanOrEqual(WIDTH - 9.99);
  }
  labels.slice(1).forEach((l, i) => expect(l.dot - labels[i]!.dot).toBeGreaterThanOrEqual(11.99));
  for (const side of ["above", "below"]) {
    const row = labels.filter((l) => l.side === side);
    row.slice(1).forEach((l, i) => expect(l.x - l.width / 2).toBeGreaterThan(row[i]!.x + row[i]!.width / 2));
  }
});

test("dots follow a log scale", () => {
  const [a, b, c] = layout(items(10, [1], [100]), WIDTH).map((l) => l.dot);
  expect(b! - a!).toBeCloseTo(c! - b!);
});

test("dots with no clear difference touch", () => {
  const labels = layout(items(1, [1.01, true], [40]), WIDTH);
  expect(Math.abs(labels[1]!.dot - labels[0]!.dot)).toBeCloseTo(17);
});

test("long names break near the middle", () => {
  expect(wrap("Hash map")).toEqual(["Hash map"]);
  expect(wrap("Try every pair")).toEqual(["Try every pair"]);
  expect(wrap("Largest three, smallest two")).toEqual(["Largest three,", "smallest two"]);
});

test("time shows the order, memory shows the amount too", () => {
  const report = {
    rows: [
      { id: "fast", label: "Hash map", ms: 0.1, bytes: 38_000, time: "O(n)", space: "O(n)" },
      { id: USER, label: "Your code", ms: 18, bytes: 424, timeGrowth: { exponent: 2, words: "close to quadratic" } },
    ],
  } as unknown as Report;
  expect(stops(report, "ms").map((s) => s.lines)).toEqual([["Hash map", "O(n)"], ["Your code", "about O(n\u00b2)"]]);
  expect(stops(report, "bytes").map((s) => s.lines)).toEqual([["Your code", "424 B"], ["Hash map", "38 KB", "O(n)"]]);
});

test("without a clear growth, the time itself is shown", () => {
  expect(measuredOrder(undefined)).toBe("");
  expect(measuredOrder({ exponent: 1.5, words: "grew about 31x when the input grew 10x" })).toBe("");
});
