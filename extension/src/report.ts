import { compare, growth, median, times } from "./stats";
import { USER, type Cell, type Comparison, type Pack, type PackBundle, type RawRun, type Report, type Row, type TableCell, type Verdict } from "./types";

const CLEARLY_WORSE = 0.3;
const CLOSE = 2;
/** This many times faster than the slow solution is a decent answer, even far behind a rare trick. */
const DECENT = 5;
const HALFWAY = 0.5;

function middle(cell: Cell | undefined): number | undefined {
  const samples = cell?.samples.filter((s): s is number => s !== null) ?? [];
  return cell?.status === "ok" && samples.length ? median(samples) : undefined;
}

function points(cells: Record<number, Cell>, value: (c: Cell) => number | undefined): [number, number][] {
  return Object.entries(cells).flatMap(([size, cell]) => {
    const v = value(cell);
    return v === undefined ? [] : [[Number(size), v] as [number, number]];
  });
}

/** "2.1x slower", from the user's side. */
export function versusText(c: Comparison): string {
  if (c.verdict === "same") return "about the same";
  return c.verdict === "slower" ? `${times(c.ratio)}x slower` : `${times(1 / c.ratio)}x faster`;
}

export function headline(rows: Row[]): string {
  const others = rows.filter((r) => r.versus);
  const first = others[0]!;
  const last = others.at(-1)!;
  if (others.every((r) => r.versus!.verdict === "faster")) {
    return `${capital(versusText(first.versus!))} than the fastest reference, "${first.label}"`;
  }
  const parts = [phrase(first)];
  if (last !== first) parts.push(phrase(last));
  return capital(parts.join(", "));
}

/** 0 at our best solution, 1 at the slow one, on a log scale like the line in the panel. */
export function position(best: Comparison, slow: Comparison): number {
  const [behind, ahead] = [Math.log(Math.max(1, best.ratio)), Math.log(Math.max(1, 1 / slow.ratio))];
  return behind + ahead > 0 ? behind / (behind + ahead) : 1;
}

/** The one thing to read. Praise comes first, and what is left to gain is a small note. */
export function verdict(rows: Row[], slowsDown: boolean): Verdict {
  const others = rows.filter((r) => r.versus);
  const best = others[0]!;
  const slow = others.at(-1)!;
  const v = best.versus!;
  const beatsSlow = slow !== best && slow.versus!.verdict === "faster";
  const ahead = beatsSlow ? `${capital(versusText(slow.versus!))} than "${slow.label}"` : "";
  if (slowsDown && v.verdict !== "slower") {
    return { tone: "close", title: "Fast, until the input grows", hint: ahead, note: "On big inputs, our best pulls ahead." };
  }
  if (v.verdict !== "slower") {
    const beatsAll = others.every((r) => r.versus!.verdict === "faster");
    return {
      tone: "good",
      title: beatsAll ? "Yay! You beat our best" : "Yay! As fast as our best",
      hint: beatsAll ? `${capital(versusText(v))} than "${best.label}"` : ahead,
      note: "",
    };
  }
  const gain = `Our best is ${times(v.ratio)}x faster`;
  if (beatsSlow && position(v, slow.versus!) < HALFWAY) {
    return { tone: "good", title: "Yay! That's fast", hint: ahead, note: `You can do even better: ${gain[0]!.toLowerCase()}${gain.slice(1)}.` };
  }
  if (v.ratio < CLOSE || (beatsSlow && slow.versus!.ratio <= 1 / DECENT)) {
    return { tone: "close", title: "Good start", hint: ahead, note: `${gain}.` };
  }
  const near = slow === best || beatsSlow ? ahead : `${capital(versusText(slow.versus!))} ${slow.versus!.verdict === "same" ? "as" : "than"} "${slow.label}"`;
  return { tone: "bad", title: "There's a faster way", hint: near, note: `${gain}.` };
}

function phrase(row: Row): string {
  const text = versusText(row.versus!);
  return `${text} ${row.versus!.verdict === "same" ? "as" : "than"} "${row.label}"`;
}

function capital(text: string): string {
  return text[0]!.toUpperCase() + text.slice(1);
}

export function buildReport(bundle: PackBundle, raw: RawRun, userCode: string): Report {
  const { pack, sources } = bundle;
  const size = raw.graphSize;
  const user = raw.cells[USER]!;
  const measured = [{ id: USER, label: "Your code" }, ...pack.solutions];

  const rows: Row[] = measured
    .map((s): Row => {
      const cells = raw.cells[s.id]!;
      const row: Row = {
        id: s.id,
        label: s.label,
        code: s.id === USER ? userCode : sources[s.id]!,
        ms: middle(cells[size])! * 1000,
        bytes: cells[size]!.bytes,
      };
      if (!pack.noGrowth) {
        row.timeGrowth = growth(points(cells, middle));
        row.spaceGrowth = growth(points(cells, (c) => (c.bytes === undefined ? undefined : Math.max(c.bytes, 1))));
      }
      const checked = pack.solutions.find((p) => p.id === s.id);
      if (checked) {
        row.time = checked.time;
        row.space = checked.space;
        row.why = pack.why[s.id];
        row.versus = compare(user[size]!.samples, cells[size]!.samples) ?? undefined;
      }
      return row;
    })
    .sort((a, b) => a.ms - b.ms);

  const table: TableCell[] = measured.flatMap((s) =>
    pack.sizes.map((n): TableCell => {
      const cell = raw.cells[s.id]![n]!;
      const ms = middle(cell);
      return {
        id: s.id,
        label: s.label,
        size: n,
        status: cell.status,
        ms: ms === undefined ? undefined : ms * 1000,
        bytes: cell.bytes,
        versus: s.id === USER ? undefined : (compare(user[n]!.samples, cell.samples) ?? undefined),
      };
    }),
  );

  const base = rows.find((r) => r.id === pack.baseline)!;
  const mine = rows.find((r) => r.id === USER)!;
  const slowsDown = Boolean(mine.timeGrowth && base.timeGrowth && mine.timeGrowth.exponent - base.timeGrowth.exponent > CLEARLY_WORSE);
  const warnings: string[] = [];
  if (rows.some((r) => r.versus?.noisy)) warnings.push("Noisy run. Close other apps and try again.");

  return {
    slug: pack.slug,
    title: pack.title,
    unit: pack.unit,
    size,
    rounds: user[size]!.samples.filter((s) => s !== null).length,
    headline: headline(rows),
    verdict: verdict(rows, slowsDown),
    rows,
    warnings,
    notes: notes(pack, raw, rows),
    table,
  };
}

function notes(pack: Pack, raw: RawRun, rows: Row[]): string[] {
  const out: string[] = [];
  if (raw.graphSize < pack.sizes.at(-1)!) {
    const next = pack.sizes[pack.sizes.indexOf(raw.graphSize) + 1]!;
    const slow = rows.filter((r) => raw.cells[r.id]![next]!.status !== "ok");
    const names = slow.map((r) => (r.id === USER ? "your code" : `"${r.label}"`)).join(" and ");
    if (slow.length) {
      const deep = slow.some((r) => raw.cells[r.id]![next]!.status === "too deep");
      out.push(`${capital(names)} ${slow.length > 1 ? "were" : "was"} ${deep ? "too deep in recursion" : "too slow"} for bigger inputs.`);
    }
  }
  if (raw.pythonCache) {
    out.push("Your recursion was too deep for the browser's built-in @cache, so every solution ran again with a slower one.");
  }
  if (pack.noGrowth) out.push(`No growth result. ${pack.noGrowth}`);
  out.push("On the lines, equal steps multiply the value.");
  out.push("Memory is the peak extra memory allocated by the code. It leaves out the input and the call stack. LeetCode counts the whole Python program, so its number is much higher.");
  out.push("Browser Python is slower than normal Python, so compare the ratios.");
  return out;
}
