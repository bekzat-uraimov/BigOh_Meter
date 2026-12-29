import { benchmark, startPython } from "./engine";
import type { PanelState, ToBackground, ToOffscreen } from "./types";

/** Runs one benchmark at a time. A new run from the same tab replaces its old one. */

interface Job {
  tab: number;
  run: number;
  slug: string;
  code: string;
  cancel(): void;
  cancelled: Promise<void>;
}

const queue: Job[] = [];
let current: Job | null = null;

const hidden = new Set<number>();
let wake: (() => void)[] = [];

function report({ tab, run }: Job, state: PanelState): void {
  const message: ToBackground = { to: "background", type: "state", tab, run, state };
  chrome.runtime.sendMessage(message).catch(() => {});
}

function whenVisible(tab: number): Promise<void> {
  return hidden.has(tab) ? new Promise<void>((resolve) => wake.push(resolve)).then(() => whenVisible(tab)) : Promise.resolve();
}

function setVisible(tab: number, visible: boolean): void {
  if (visible) hidden.delete(tab);
  else hidden.add(tab);
  const waiting = wake;
  wake = [];
  waiting.forEach((f) => f());
}

function cancelTab(tab: number): void {
  if (current?.tab === tab) current.cancel();
  for (let i = queue.length - 1; i >= 0; i--) {
    if (queue[i]!.tab === tab) queue.splice(i, 1);
  }
}

function add(tab: number, run: number, slug: string, code: string): void {
  cancelTab(tab);
  let cancel = () => {};
  const cancelled = new Promise<void>((resolve) => (cancel = resolve));
  queue.push({ tab, run, slug, code, cancel, cancelled });
  void next();
}

async function next(): Promise<void> {
  const job = current ? undefined : queue.shift();
  if (!job) return;
  current = job;
  let state: PanelState;
  try {
    state = await benchmark(job.slug, job.code, {
      boot: startPython,
      cancelled: job.cancelled,
      whenVisible: () => whenVisible(job.tab),
      progress: (progress) => report(job, { kind: "running", progress, paused: hidden.has(job.tab) }),
      early: (early) => report(job, { kind: "early", report: early }),
    });
  } catch (e) {
    state = { kind: "error", message: e instanceof Error ? e.message : String(e) };
  }
  current = null;
  report(job, state);
  void next();
}

chrome.runtime.onMessage.addListener((message: ToOffscreen, sender) => {
  if (message.to !== "offscreen" || sender.tab) return;
  if (message.type === "run") add(message.tab, message.run, message.slug, message.code);
  else if (message.type === "cancel") cancelTab(message.tab);
  else setVisible(message.tab, message.visible);
});
