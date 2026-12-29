import { expect, test } from "vitest";
import { compare, exponent, growth, median } from "../../src/stats";

const wobble = (base: number, width: number) => Array.from({ length: 15 }, (_, i) => base * (1 + width * Math.sin(i * 7)));

test("median of odd and even lists", () => {
  expect(median([3, 1, 2])).toBe(2);
  expect(median([4, 1, 2, 3])).toBe(2.5);
});

test("a solution against itself shows no clear difference", () => {
  expect(compare(wobble(1, 0.03), wobble(1, -0.03))!.verdict).toBe("same");
});

test("a clear gap is called with its direction", () => {
  expect(compare(wobble(1.2, 0.02), wobble(1, -0.02))!.verdict).toBe("slower");
  expect(compare(wobble(0.5, 0.02), wobble(1, -0.02))!.verdict).toBe("faster");
});

test("a gap under 5% is not reported, even when steady", () => {
  const c = compare(Array(15).fill(1.04), Array(15).fill(1))!;
  expect(c.low).toBeGreaterThan(1);
  expect(c.verdict).toBe("same");
});

test("a wide interval is noisy", () => {
  expect(compare(wobble(2, 0.6), Array(15).fill(1))!.noisy).toBe(true);
  expect(compare(wobble(2, 0.01), Array(15).fill(1))!.noisy).toBe(false);
});

test("the interval is the same every time", () => {
  expect(compare(wobble(2, 0.2), wobble(1, 0.1))).toEqual(compare(wobble(2, 0.2), wobble(1, 0.1)));
});

test("only blocks with both samples count", () => {
  expect(compare([null, 2, 2], [1, null, 1])!.ratio).toBe(2);
  expect(compare([null, 2], [1, null])).toBeNull();
});

test("exponent of exact powers", () => {
  expect(exponent([[10, 100], [100, 10000], [1000, 1e6]])).toBeCloseTo(2);
});

test("growth words follow the table", () => {
  const at = (e: number) => growth([10, 100, 1000].map((n) => [n, n ** e]))!.words;
  expect(at(0.1)).toBe("close to constant");
  expect(at(1.1)).toBe("close to linear");
  expect(at(2)).toBe("close to quadratic");
  expect(at(3)).toBe("close to cubic");
  expect(at(1.5)).toBe("grew about 1,000x when the input grew 100x");
});

test("growth uses the largest three sizes and needs three", () => {
  expect(growth([[1, 50], [10, 10], [100, 100], [1000, 1000]])!.words).toBe("close to linear");
  expect(growth([[10, 10], [100, 100]])).toBeUndefined();
});
