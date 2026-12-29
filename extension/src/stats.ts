import type { Comparison, Growth } from "./types";

const RESAMPLES = 2000;
const SEED = 1;
const SAME_LOW = 0.95;
const SAME_HIGH = 1.05;
const NOISY_WIDTH = 0.3;

/** Small seeded generator, so the same samples always give the same interval. */
function seededRandom(seed: number): () => number {
  let a = seed;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function median(values: number[]): number {
  const sorted = [...values].sort((a, b) => a - b);
  const mid = sorted.length >> 1;
  return sorted.length % 2 ? sorted[mid]! : (sorted[mid - 1]! + sorted[mid]!) / 2;
}

/** Compare two solutions block by block. Returns null when no block has both. */
export function compare(user: (number | null)[], reference: (number | null)[]): Comparison | null {
  const ratios: number[] = [];
  user.forEach((u, i) => {
    const r = reference[i];
    if (u != null && r != null && r > 0) ratios.push(u / r);
  });
  if (!ratios.length) return null;

  const random = seededRandom(SEED);
  const medians = Array.from({ length: RESAMPLES }, () =>
    median(ratios.map(() => ratios[Math.floor(random() * ratios.length)]!)),
  ).sort((a, b) => a - b);
  const ratio = median(ratios);
  const low = medians[Math.floor(RESAMPLES * 0.025)]!;
  const high = medians[Math.ceil(RESAMPLES * 0.975) - 1]!;

  const same = (low <= 1 && high >= 1) || (ratio >= SAME_LOW && ratio <= SAME_HIGH);
  return {
    ratio,
    low,
    high,
    verdict: same ? "same" : ratio < 1 ? "faster" : "slower",
    noisy: high - low > NOISY_WIDTH * ratio,
  };
}

/** Slope of log(value) against log(size). */
export function exponent(points: [size: number, value: number][]): number {
  const xs = points.map(([n]) => Math.log(n));
  const ys = points.map(([, v]) => Math.log(v));
  const mx = xs.reduce((a, b) => a + b) / xs.length;
  const my = ys.reduce((a, b) => a + b) / ys.length;
  const top = xs.reduce((sum, x, i) => sum + (x - mx) * (ys[i]! - my), 0);
  return top / xs.reduce((sum, x) => sum + (x - mx) ** 2, 0);
}

export function times(x: number): string {
  return x < 10 ? String(Number(x.toFixed(1))) : Math.round(x).toLocaleString("en-US");
}

/** Describe growth from the largest three sizes. Fewer than three gives nothing. */
export function growth(points: [size: number, value: number][]): Growth | undefined {
  const used = [...points].sort((a, b) => a[0] - b[0]).slice(-3);
  if (used.length < 3 || used.some(([, v]) => v <= 0)) return undefined;
  const e = exponent(used);
  const [n0, v0] = used[0]!;
  const [n2, v2] = used[2]!;
  let words = `grew about ${times(v2 / v0)}x when the input grew ${times(n2 / n0)}x`;
  if (e < 0.2) words = "close to constant";
  else if (e >= 0.8 && e <= 1.25) words = "close to linear";
  else if (e >= 1.75 && e <= 2.25) words = "close to quadratic";
  else if (e >= 2.75 && e <= 3.25) words = "close to cubic";
  return { exponent: e, words };
}
