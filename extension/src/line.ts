import { formatBytes, formatMs, formatOrder } from "./format";
import { sameMemory, type Metric } from "./chart";
import { USER, type Growth, type Report } from "./types";

const SVG = "http://www.w3.org/2000/svg";
const LINE_HEIGHT = 17;
/** Width of one character in the panel's font at 12.5px. */
const CHAR_WIDTH = 7.6;
const LABEL_GAP = 12;
const EDGE = 12;
const DOT = 6;
/** Half the width of the cloud. */
const USER_DOT = 11;
const TOUCH = DOT + USER_DOT;
const LONGEST = 16;

const CLOUD = "M-8.500 6.500a5 5 0 0 1-.7-9.900 5.200 5.200 0 0 1 5.300-4.800 6.200 6.200 0 0 1 10.600 2.700 4.700 4.700 0 0 1 2.200 9 4.700 4.700 0 0 1-3.200 3z";

export interface Stop {
  id: string;
  value: number;
  /** No clear difference from the user's code. */
  same: boolean;
  lines: string[];
  /** How many of the lines are the name. */
  names: number;
}

export interface Label {
  id: string;
  /** Center of the dot. */
  dot: number;
  /** Center of the text. */
  x: number;
  side: "above" | "below";
  width: number;
  lines: string[];
  names: number;
}

/** Break a long name at the space nearest its middle, so three labels always fit. */
export function wrap(name: string): string[] {
  if (name.length <= LONGEST) return [name];
  const middle = name.length / 2;
  const spaces = [...name.matchAll(/ /g)].map((m) => m.index).sort((a, b) => Math.abs(a - middle) - Math.abs(b - middle));
  return spaces.length ? [name.slice(0, spaces[0]), name.slice(spaces[0]! + 1)] : [name];
}

const MEASURED: Record<string, string> = {
  "close to constant": "about O(1)", "close to linear": "about O(n)", "close to quadratic": "about O(n\u00b2)", "close to cubic": "about O(n\u00b3)",
};

/** What the measured growth looks like. "about", because O(n) and O(n log n) measure the same. */
export function measuredOrder(growth: Growth | undefined): string {
  return (growth && MEASURED[growth.words]) ?? "";
}

/** The solutions in order, best first. */
export function stops(report: Report, metric: Metric): Stop[] {
  const time = metric === "ms";
  const best = report.rows.find((r) => r.id !== USER)!;
  return report.rows
    .filter((r) => r[metric] !== undefined)
    .map((r) => {
      const order = r.id === USER ? measuredOrder(time ? r.timeGrowth : r.spaceGrowth) : formatOrder((time ? r.time : r.space) ?? "");
      // Time shows the order alone, because the title already compares the speed. Memory has no title.
      const amount = time ? formatMs(r.ms) : formatBytes(r.bytes!);
      const detail = time ? [order || amount] : order ? [amount, order] : [amount];
      const name = wrap(r.label);
      return {
        id: r.id,
        names: name.length,
        value: Math.max(r[metric]!, Number.MIN_VALUE),
        same: r.id !== USER && (time ? r.versus?.verdict === "same" : r === best && sameMemory(report)),
        lines: [...name, ...detail],
      };
    })
    .sort((a, b) => a.value - b.value);
}

/** Positions on a log scale, with labels above or below so that none overlap. */
export function layout(items: Stop[], width: number): Label[] {
  const low = Math.log(items[0]!.value);
  const span = Math.log(items.at(-1)!.value) - low;
  const dots = items.map((s) => (span > 0 ? EDGE + ((Math.log(s.value) - low) / span) * (width - 2 * EDGE) : width / 2));

  // Solutions with no clear difference from the user's touch it.
  const me = items.findIndex((s) => s.id === USER);
  for (const step of [-1, 1]) {
    for (let i = me + step, k = 1; items[i]?.same; i += step, k++) dots[i] = dots[me]! + step * (TOUCH + (k - 1) * 2 * DOT);
  }
  // Keep every dot inside, and never on top of its neighbor. The cloud needs more room than a dot.
  const room = (i: number) => (i === me || i - 1 === me ? TOUCH : 2 * DOT);
  dots.forEach((x, i) => (dots[i] = Math.max(x, i ? dots[i - 1]! + room(i) : EDGE)));
  for (let i = dots.length - 1, limit = width - EDGE; i >= 0; i--, limit = dots[i + 1]! - room(i + 1)) {
    dots[i] = Math.min(dots[i]!, limit);
  }

  const placed: Label[] = [];
  items.forEach((item, i) => {
    const w = Math.min(width, Math.max(...item.lines.map((t) => t.length)) * CHAR_WIDTH);
    const dot = dots[i]!;
    const wanted = Math.min(Math.max(dot, w / 2), width - w / 2);
    const options = (["below", "above"] as const).map((side) => {
      const before = placed.filter((p) => p.side === side).at(-1);
      return { side, x: Math.max(wanted, before ? before.x + before.width / 2 + LABEL_GAP + w / 2 : 0) };
    });
    // The user's label prefers the space above, so it is easy to find.
    if (item.id === USER) options.reverse();
    const best = options[0]!.x - wanted <= options[1]!.x - wanted ? options[0]! : options[1]!;
    placed.push({ id: item.id, dot, x: best.x, side: best.side, width: w, lines: item.lines, names: item.names });
  });

  // A label pushed past the right edge moves back, and pushes its neighbors left.
  for (const side of ["below", "above"] as const) {
    let limit = width;
    for (const p of placed.filter((q) => q.side === side).reverse()) {
      p.x = Math.min(p.x, limit - p.width / 2);
      limit = p.x - p.width / 2 - LABEL_GAP;
    }
  }
  return placed;
}

function node(name: string, attributes: Record<string, string | number>, text?: string): SVGElement {
  const e = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attributes)) e.setAttribute(k, String(v));
  if (text !== undefined) e.textContent = text;
  return e;
}

/** One line with a dot per solution. With select, the references' dots open their code. */
export function drawLine(report: Report, metric: Metric, width: number, select?: (id: string) => void): SVGElement {
  const labels = layout(stops(report, metric), width);
  const best = report.rows.find((r) => r.id !== USER)!.id;
  const tallest = (side: Label["side"]) => Math.max(0, ...labels.filter((l) => l.side === side).map((l) => l.lines.length));
  const axis = tallest("above") * LINE_HEIGHT + 22;
  const height = axis + tallest("below") * LINE_HEIGHT + 22;
  const svg = node("svg", { viewBox: `0 0 ${width} ${height}`, class: `stops ${metric}`, role: "group" });
  svg.setAttribute("aria-label", `${metric === "ms" ? "Time" : "Extra memory"} per solution, best on the left, for ${report.size.toLocaleString("en-US")} ${report.unit}`);
  svg.append(node("line", { x1: 2, x2: width - 2, y1: axis, y2: axis, class: "rail" }));
  for (const l of labels) {
    const user = l.id === USER;
    const below = l.side === "below";
    const g = node("g", { class: `stop-dot ${user ? "mine" : l.id === best ? "best" : "other"}`, "data-id": l.id });
    g.setAttribute("aria-label", l.lines.join(", "));
    const top = below ? axis + 25 : axis - 17 - (l.lines.length - 1) * LINE_HEIGHT;
    // A short lead from the dot to a label that had to move aside.
    if (Math.abs(l.x - l.dot) > l.width / 2) {
      const near = l.x > l.dot ? l.x - l.width / 2 : l.x + l.width / 2;
      g.append(node("line", { x1: l.dot, y1: below ? axis + 8 : axis - 8, x2: near, y2: below ? axis + 14 : axis - 12, class: "lead" }));
    }
    if (select && !user) {
      g.setAttribute("role", "button");
      g.setAttribute("tabindex", "0");
      g.setAttribute("aria-expanded", "false");
      g.append(node("rect", { x: l.dot - 14, y: axis - 14, width: 28, height: 28, class: "hit" }));
      g.append(node("rect", { x: l.x - l.width / 2 - 4, y: top - 14, width: l.width + 8, height: l.lines.length * LINE_HEIGHT + 4, rx: 5, class: "hit" }));
      g.addEventListener("click", () => select(l.id));
      g.addEventListener("keydown", (e) => {
        const { key } = e as KeyboardEvent;
        if (key === "Enter" || key === " ") {
          e.preventDefault();
          select(l.id);
        }
      });
    } else {
      g.setAttribute("role", "img");
    }
    // The user's stop is a small cloud, so it stands out by shape and not only by color.
    // Placed by its own group, because the arriving animation scales the mark around its center.
    const place = node("g", { transform: `translate(${l.dot} ${axis})` });
    place.append(user ? node("path", { d: CLOUD, class: "mark" }) : node("circle", { r: DOT, class: "mark" }));
    g.append(place);
    l.lines.forEach((text, i) => g.append(node("text", { x: l.x, y: top + i * LINE_HEIGHT, "text-anchor": "middle", class: i < l.names ? "label" : i === l.names ? "amount" : "detail" }, text)));
    svg.append(g);
  }
  return svg;
}
