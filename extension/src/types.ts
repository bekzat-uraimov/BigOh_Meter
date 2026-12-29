export interface Solution {
  id: string;
  label: string;
  time: string;
  space: string;
  maxSize?: number;
}

export interface Pack {
  slug: string;
  title: string;
  unit: string;
  sizes: number[];
  solutions: Solution[];
  baseline: string;
  why: Record<string, string>;
  noGrowth?: string;
}

/** One file per problem in the built extension. */
export interface PackBundle {
  pack: Pack;
  generator: string;
  sources: Record<string, string>;
}

export const USER = "you";

/** Raw numbers for one solution at one input size. */
export interface Cell {
  status: "ok" | "too slow" | "too deep" | "failed" | "skipped";
  error?: string;
  /** Seconds per call, indexed by block. null when that block has no sample. */
  samples: (number | null)[];
  bytes?: number;
}

export interface RawRun {
  graphSize: number;
  /** cells[solution id][size] */
  cells: Record<string, Record<number, Cell>>;
  pythonCache: boolean;
}

export type Outcome =
  | { state: "done"; raw: RawRun }
  | { state: "mismatch"; input: string; got: string; want: string }
  | { state: "timeout" }
  | { state: "cancelled" }
  /** The code raised an error on this input. */
  | { state: "raised"; message: string; input: string }
  | { state: "error"; message: string };

export interface Comparison {
  /** Median of user time divided by reference time. Above 1 means the user is slower. */
  ratio: number;
  low: number;
  high: number;
  verdict: "same" | "faster" | "slower";
  noisy: boolean;
}

export interface Growth {
  exponent: number;
  words: string;
}

export interface Row {
  id: string;
  label: string;
  /** Checked labels. Missing for the user's code, which is only measured. */
  time?: string;
  space?: string;
  why?: string;
  code: string;
  ms: number;
  bytes?: number;
  timeGrowth?: Growth;
  spaceGrowth?: Growth;
  /** User compared with this row. */
  versus?: Comparison;
}

export interface TableCell {
  id: string;
  label: string;
  size: number;
  status: Cell["status"];
  ms?: number;
  bytes?: number;
  versus?: Comparison;
}

/** good: nearer to the best reference than to the slow one. close: less than 2x slower, or 5x faster than the slow one. bad: the rest. */
export type Tone = "good" | "close" | "bad";

export interface Verdict {
  tone: Tone;
  title: string;
  hint: string;
  /** What is left to gain, in small print. */
  note: string;
}

export interface Report {
  slug: string;
  title: string;
  unit: string;
  size: number;
  rounds: number;
  headline: string;
  verdict: Verdict;
  /** Fastest first, the user's code included. */
  rows: Row[];
  /** Things that change how to read the result. Always visible. */
  warnings: string[];
  /** Background facts, shown under Details. */
  notes: string[];
  table: TableCell[];
}

export interface Progress {
  text: string;
  fraction: number;
}

/** What the panel shows. */
export type PanelState =
  | { kind: "ready"; slug: string }
  | { kind: "loading" }
  | { kind: "running"; progress: Progress; paused: boolean }
  /** A first result, while more rounds are still running. */
  | { kind: "early"; report: Report }
  | { kind: "result"; report: Report }
  /** Measured, but LeetCode has not answered yet. */
  | { kind: "judging" }
  | { kind: "rejected" }
  /** The submitted code raised an error. */
  | { kind: "crash"; message: string; input?: string }
  | { kind: "no-pack" }
  | { kind: "language"; lang: string }
  | { kind: "mismatch"; slug: string; input: string; got: string; want: string }
  | { kind: "timeout" }
  | { kind: "cancelled" }
  | { kind: "unreadable" }
  /** The extension was updated or reloaded, and this page still runs the old copy. */
  | { kind: "stale" }
  /** Nothing has come back for a while. A later message still replaces this. */
  | { kind: "slow-start" }
  | { kind: "error"; message: string };

export interface Settings {
  auto: boolean;
  collapsed: boolean;
  debug: boolean;
}

export const DEFAULT_SETTINGS: Settings = { auto: true, collapsed: false, debug: false };

export type ToBackground =
  | { to: "background"; type: "run"; run: number; slug: string; code: string }
  | { to: "background"; type: "cancel" }
  | { to: "background"; type: "visible"; visible: boolean }
  /** Nothing has run for a while, so the offscreen document can go. */
  | { to: "background"; type: "idle" }
  | { to: "background"; type: "state"; tab: number; run: number; state: PanelState };

export type ToOffscreen =
  | { to: "offscreen"; type: "run"; tab: number; run: number; slug: string; code: string }
  | { to: "offscreen"; type: "cancel"; tab: number }
  | { to: "offscreen"; type: "visible"; tab: number; visible: boolean };

export interface ToContent {
  to: "content";
  /** The run this belongs to, so a late message cannot land on newer code. */
  run: number;
  state: PanelState;
}
