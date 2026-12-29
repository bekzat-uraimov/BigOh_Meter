import { USER, type Report, type TableCell } from "./types";

const SVG = "http://www.w3.org/2000/svg";
const WIDTH = 332;
const PAD = 9;
/** A much slower solution leaves through the top, so the others keep their shape. */
const ROOM = 6;
const STEPS = 60;
const DASH = "0.1 7";

export type Metric = "ms" | "bytes";
type Point = [size: number, value: number];

export interface Series {
  id: string;
  points: Point[];
}

export interface Plot {
  series: Series[];
  maxSize: number;
  maxValue: number;
}

function points(cells: TableCell[], id: string, metric: Metric): Point[] {
  return cells
    .filter((c) => c.id === id && c.status === "ok" && c[metric] !== undefined)
    .map((c): Point => [c.size, c[metric]!])
    .sort((a, b) => a[0] - b[0]);
}

/** Null when there are too few sizes for a line, such as in the first result. */
export function plan(report: Report, metric: Metric): Plot | null {
  const best = report.rows.find((r) => r.id !== USER)!.id;
  const all = report.rows.map((r) => ({ id: r.id, points: points(report.table, r.id, metric) }));
  const main = all.filter((s) => s.id === USER || s.id === best);
  if (main.some((s) => s.points.length < 2)) return null;

  // Up to the largest size everyone finished, if that leaves enough points. Otherwise all of them.
  const shared = main.every((s) => s.points.filter(([n]) => n <= report.size).length > 1);
  const last = Math.max(...main.flatMap((s) => s.points.map(([n]) => n)));
  const maxSize = shared ? report.size : last;
  const series = all.map((s) => ({ ...s, points: s.points.filter(([n]) => n <= maxSize) })).filter((s) => s.points.length);
  const top = (s: Series[]) => Math.max(...s.flatMap((x) => x.points.map(([, v]) => v)));
  const near = top(series.filter((s) => s.id === USER || s.id === best));
  return { series, maxSize, maxValue: Math.min(top(series), near * ROOM) };
}

/** Between two measured sizes, assume steady growth: a straight line on log scales. */
export function valueAt(points: Point[], size: number): number {
  if (points.length === 1) return points[0]![1];
  let i = points.findIndex(([n]) => n >= size);
  if (i < 1) i = i === 0 ? 1 : points.length - 1;
  const [[n0, v0], [n1, v1]] = [points[i - 1]!, points[i]!];
  const power = v0 > 0 && v1 > 0 ? Math.max(0, Math.log(v1 / v0) / Math.log(n1 / n0)) : 0;
  return v0 * (size / n0) ** power;
}

function node(name: string, attributes: Record<string, string | number>): SVGElement {
  const e = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attributes)) e.setAttribute(k, String(v));
  return e;
}

export function drawChart(report: Report, plot: Plot, metric: Metric, height: number): SVGElement {
  const x = (size: number) => PAD + ((WIDTH - 2 * PAD) * size) / plot.maxSize;
  const y = (value: number) => height - 3 - ((height - 3 - PAD) * value) / (plot.maxValue || 1);
  const svg = node("svg", { viewBox: `0 0 ${WIDTH} ${height}`, class: "chart", role: "img" });
  svg.setAttribute("aria-label", `${metric === "ms" ? "Time" : "Memory"} as the input grows. The list and the full report have the numbers.`);

  const defs = node("defs", {});
  const fill = node("linearGradient", { id: `fill-${metric}`, x1: 0, x2: 0, y1: 0, y2: 1 });
  fill.append(node("stop", { offset: 0, class: "from" }), node("stop", { offset: 1, class: "to" }));
  defs.append(fill);
  svg.append(defs);
  for (const part of [0, 0.5, 1]) svg.append(node("line", { x1: 0, x2: WIDTH, y1: y(plot.maxValue * part), y2: y(plot.maxValue * part), class: "grid" }));

  const best = report.rows.find((r) => r.id !== USER)!;
  const same = metric === "ms" ? best.versus?.verdict === "same" : sameMemory(report);
  // Slowest first, so the user's line is drawn over the others.
  const order = [...plot.series].reverse().sort((a, b) => Number(a.id === USER) - Number(b.id === USER));
  let bestLine: SVGElement | null = null;
  for (const s of order) {
    const end = s.points.at(-1)!;
    const steps = Array.from({ length: STEPS + 1 }, (_, i) => (end[0] * i) / STEPS).map((n): Point => [n, n ? valueAt(s.points, n) : 0]);
    if (s.points.length === 1) steps.splice(0, steps.length - 1);
    const line = steps.filter(([, v]) => v <= plot.maxValue * 1.25).map(([n, v]) => `${x(n).toFixed(1)} ${y(v).toFixed(1)}`);
    const d = `M${line.join("L")}`;
    const role = s.id === USER ? "mine" : s.id === best.id ? "best" : "other";
    if (role === "mine") svg.append(node("path", { d: `${d}L${x(end[0]).toFixed(1)} ${height}L${x(0)} ${height}z`, fill: `url(#fill-${metric})` }));
    const path = node("path", { d, class: `line ${role}` });
    svg.append(path);
    if (role === "best") bestLine = path;
    if (role === "mine") svg.append(node("circle", { cx: x(end[0]), cy: y(end[1]), r: 5, class: "end" }));
    else if (end[0] < plot.maxSize && end[1] <= plot.maxValue) svg.append(node("circle", { cx: x(end[0]), cy: y(end[1]), r: 3, class: `stop ${role}` }));
  }
  // Two lines on top of each other look like one, so the best one becomes dots on the user's.
  if (same && bestLine) {
    bestLine.setAttribute("stroke-dasharray", DASH);
    svg.insertBefore(bestLine, svg.querySelector(".end"));
  }
  return svg;
}

const SAME_BYTES = 256;
const SAME_SHARE = 0.05;

/** Less than 5% or 256 bytes apart. Every call allocates a little that has nothing to do with the method. */
export function sameMemory(report: Report): boolean {
  const mine = report.rows.find((r) => r.id === USER)!.bytes;
  const best = report.rows.find((r) => r.id !== USER)!.bytes;
  if (mine === undefined || best === undefined) return false;
  return Math.abs(mine - best) <= Math.max(SAME_BYTES, best * SAME_SHARE);
}
