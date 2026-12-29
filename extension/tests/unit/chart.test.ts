import { expect, test } from "vitest";
import { plan, sameMemory, valueAt } from "../../src/chart";
import { USER, type Report, type Row, type TableCell } from "../../src/types";

type Values = Record<number, number>;

function report(size: number, cells: Record<string, Values>): Report {
  const rows = Object.entries(cells).map(([id, v]) => ({ id, label: id, code: "", ms: v[size]!, bytes: v[size]! }) as Row);
  const table = Object.entries(cells).flatMap(([id, v]) =>
    Object.entries(v).map(([n, value]): TableCell => ({ id, label: id, size: Number(n), status: "ok", ms: value, bytes: value })));
  return { size, rows: rows.sort((a, b) => a.ms - b.ms), table } as Report;
}

const FAST = { 100: 1, 300: 3, 1000: 10, 3000: 30, 10000: 100 };
const SLOW = { 100: 10, 300: 90, 1000: 1000 };

test("time stops at the largest size everyone finished, and a slow line may leave the top", () => {
  const p = plan(report(1000, { [USER]: FAST, fast: FAST, slow: SLOW }), "ms")!;
  expect(p.maxSize).toBe(1000);
  expect(p.maxValue).toBe(60);
  expect(p.series.map((s) => s.points.length)).toEqual([3, 3, 3]);
});

test("a slow user keeps the whole line in view", () => {
  expect(plan(report(1000, { fast: FAST, [USER]: SLOW, slow: SLOW }), "ms")!.maxValue).toBe(1000);
});

test("with too few small sizes, the line uses all of them", () => {
  const late = { 1000: 10, 3000: 30, 10000: 100 };
  expect(plan(report(1000, { [USER]: late, fast: late, slow: SLOW }), "bytes")!.maxSize).toBe(10000);
});

test("one size is not a line", () => {
  expect(plan(report(20, { [USER]: { 20: 1 }, fast: { 20: 1 } }), "ms")).toBeNull();
});

test("the line goes through every measured point and grows steadily between them", () => {
  const points: [number, number][] = [[10, 1], [100, 100]];
  expect(valueAt(points, 10)).toBeCloseTo(1);
  expect(valueAt(points, 100)).toBeCloseTo(100);
  expect(valueAt(points, 50)).toBeCloseTo(25);
  expect(valueAt([[10, 0], [100, 0]], 50)).toBe(0);
});

test("small differences in memory count as the same", () => {
  const with_ = (mine: number, best: number) => ({ rows: [{ id: USER, bytes: mine }, { id: "fast", bytes: best }] }) as Report;
  expect(sameMemory(with_(600, 424))).toBe(true);
  expect(sameMemory(with_(38_900, 38_000))).toBe(true);
  expect(sameMemory(with_(80_000, 38_000))).toBe(false);
});
