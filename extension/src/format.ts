export function formatMs(ms: number): string {
  if (ms < 0.001) return `${trim(ms * 1e6)} ns`;
  if (ms < 1) return `${trim(ms * 1000)} \u00b5s`;
  return ms < 1000 ? `${trim(ms)} ms` : `${trim(ms / 1000)} s`;
}

export function formatBytes(bytes: number): string {
  if (bytes < 1000) return `${bytes} B`;
  return bytes < 1e6 ? `${trim(bytes / 1000)} KB` : `${trim(bytes / 1e6)} MB`;
}

/** "O(n^2)" reads better as "O(n\u00b2)". Other powers stay as they are. */
export function formatOrder(order: string): string {
  return order.replace(/\^2(?![\d.^])/g, "\u00b2").replace(/\^3(?![\d.^])/g, "\u00b3");
}

function trim(x: number): string {
  return x < 10 ? x.toFixed(1) : Math.round(x).toLocaleString("en-US");
}
