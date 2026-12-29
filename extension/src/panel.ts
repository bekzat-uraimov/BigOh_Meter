import { NAME } from "./config";
import { drawChart, plan, sameMemory, type Metric } from "./chart";
import { formatBytes, formatMs, formatOrder } from "./format";
import { drawLine } from "./line";
import css from "./panel.css";
import { Pet } from "./pet";
import type { CloudName } from "./cloud";
import { versusText } from "./report";
import { times } from "./stats";
import { USER, type PanelState, type Report, type Row, type Settings, type Tone } from "./types";

interface Actions {
  run(): void;
  cancel(): void;
  close(): void;
  setAuto(on: boolean): void;
  setCollapsed(on: boolean): void;
}

/** Asked for once, because this throws in a page that outlived an extension reload. */
const CLOUDS = chrome.runtime.getURL("cloud/");

type Mood = Tone | "neutral";
/** What a button under the line opens. One at a time. */
type View = "" | "memory" | "code" | "report";

/** Code is being timed, or is about to be, so nothing else may use the computer. */
const TIMING = new Set<PanelState["kind"]>(["loading", "running", "early", "judging"]);

const CLOUD_FOR: Record<Tone, CloudName> = { good: "happy", close: "think", bad: "worried" };
const CHART_HEIGHT: Record<Metric, number> = { ms: 112, bytes: 76 };
const LINE_WIDTH = 354;

type Child = Node | string | false | undefined;

/** Text always goes in as text nodes, because some of it comes from code or errors. */
function el<K extends keyof HTMLElementTagNameMap>(tag: K, props: Partial<HTMLElementTagNameMap[K]> = {}, ...children: Child[]): HTMLElementTagNameMap[K] {
  const e = Object.assign(document.createElement(tag), props);
  e.append(...children.filter((c): c is Node | string => Boolean(c)));
  return e;
}

export class Panel {
  private host = el("div");
  private root = el("section", { className: "panel", hidden: true });
  private pet = new Pet(CLOUDS);
  private title = el("h2");
  private hint = el("p", { className: "hint" });
  private note = el("p", { className: "small" });
  private command = el("span", { className: "command" }, "bigoh");
  private toggle = el("button", { className: "word", type: "button" });
  private body = el("div", { className: "body", id: "body" });
  private status = el("p", { className: "soft" });
  private bar = el("progress", { max: 1 });
  private state: PanelState | null = null;
  private settings: Settings | null = null;
  /** Kept while the first result is replaced by the final one. */
  private chosen = "";
  private view: View = "";

  constructor(private actions: Actions) {
    this.root.setAttribute("aria-label", NAME);
    this.title.setAttribute("role", "status");
    this.bar.setAttribute("aria-label", "Benchmark progress");
    this.toggle.setAttribute("aria-controls", "body");
    this.toggle.onclick = () => actions.setCollapsed(!this.settings?.collapsed);
    const close = el("button", { className: "word", type: "button", onclick: () => this.close() }, "close");
    this.root.append(
      el("div", { className: "prompt" }, this.command, this.toggle, close),
      el("header", {}, this.pet.element, el("div", { className: "words" }, this.title, this.hint, this.note)),
      this.body,
    );
    // The shadow root keeps the page's styles out.
    this.host.attachShadow({ mode: "open" }).append(el("style", { textContent: css }), this.root);
  }

  configure(settings: Settings): void {
    this.settings = settings;
    this.body.hidden = settings.collapsed;
    this.root.classList.toggle("folded", settings.collapsed);
    if (settings.collapsed) this.pet.settle();
    this.toggle.textContent = settings.collapsed ? "show" : "hide";
    this.toggle.setAttribute("aria-expanded", String(!settings.collapsed));
    this.root.querySelectorAll<HTMLInputElement>(".auto input").forEach((box) => (box.checked = settings.auto));
  }

  show(state: PanelState): void {
    // Attached to <html>, outside the part of the page that LeetCode redraws when it navigates.
    if (!this.host.isConnected) document.documentElement.append(this.host);
    this.root.hidden = false;
    const before = this.state?.kind;
    if (state.kind === "running" && (before === "running" || before === "early")) {
      // An early result stays up while the remaining rounds only move the bar.
      this.showProgress(state);
      return;
    }
    if (state.kind === "loading") {
      this.chosen = "";
      this.view = "";
    }
    this.state = state;
    this.root.dataset.state = state.kind;
    this.render(state);
  }

  hide(): void {
    this.root.hidden = true;
    this.pet.settle();
  }

  private close(): void {
    this.hide();
    this.actions.close();
  }

  private showProgress(state: Extract<PanelState, { kind: "running" }>): void {
    this.status.textContent = state.paused ? "Paused while this tab is hidden" : state.progress.text;
    this.bar.value = state.progress.fraction;
  }

  private button(text: string, onclick: () => void): HTMLButtonElement {
    return el("button", { type: "button", onclick }, text);
  }

  private auto(): HTMLElement {
    const box = el("input", { type: "checkbox", checked: this.settings?.auto ?? true });
    box.onchange = () => this.actions.setAuto(box.checked);
    return el("label", { className: "auto" }, box, "Measure when I submit");
  }

  private render(state: PanelState): void {
    const row = (...buttons: Child[]) => el("div", { className: "actions" }, ...buttons);
    const again = () => this.button("Run again", this.actions.run);
    const cancel = () => this.button("Cancel", this.actions.cancel);
    const say = (cloud: CloudName, title: string, hint: string, ...body: Child[]) => {
      this.head(cloud, "neutral", title, hint);
      this.body.replaceChildren(...body.filter((c): c is Node | string => Boolean(c)));
    };
    switch (state.kind) {
      case "ready":
        return say("think", "Accepted. Ready to measure.", "", row(this.button("Run benchmark", this.actions.run)), this.auto());
      case "loading":
        this.bar.removeAttribute("value");
        return say("think", "Getting ready", "", this.bar, row(cancel()));
      case "running":
        this.showProgress(state);
        return say("think", "Measuring your code", "", this.bar, this.status, row(cancel()));
      case "judging":
        return say("think", "Measured. Waiting for LeetCode", "Your result shows as soon as the code is accepted.");
      case "early":
      case "result":
        return this.result(state.report, state.kind === "result");
      case "rejected":
        return say("sleep", "Not accepted yet", "Fix it and submit again to see your speed.", this.auto());
      case "crash":
        return say("worried", "Your code hit an error", "If LeetCode accepts it, the mistake is probably ours.", el("pre", {}, state.message),
          ...(state.input === undefined ? [] : [el("h3", { className: "after" }, "Input"), el("pre", {}, state.input)]), row(again()));
      case "no-pack":
        return say("sleep", "No benchmark for this problem yet", "", this.auto());
      case "language":
        return say("sleep", `${NAME} only measures Python 3`, `This submission used ${state.lang}.`, this.auto());
      case "mismatch":
        return say("think", "Our answer differs from yours", "", ...this.mismatch(state), row(again(), this.copy("Copy details", () => mismatchText(state))));
      case "timeout":
        return say("worried", "Too slow to measure in the browser", "", row(again()));
      case "cancelled":
        return say("sleep", "Benchmark cancelled", "", row(again()), this.auto());
      case "unreadable":
        return say("sleep", "Could not read this submission", "LeetCode may have changed its page. Your submission is not affected.");
      case "stale":
        return say("sleep", "Refresh this page", "The extension was updated, and this tab still has the old copy. Refresh, then submit again.");
      case "slow-start":
        return say("sleep", "Python has not started", "Another tab may still be measuring. If not, refresh this page and submit again.", row(again(), cancel()));
      case "error":
        return say("sleep", "The benchmark could not run", "", el("pre", {}, state.message), row(again()));
    }
  }

  private head(cloud: CloudName, mood: Mood, title: string, hint: string, note = ""): void {
    this.root.dataset.mood = mood;
    this.root.classList.remove("wide");
    this.pet.show(cloud, this.state !== null && TIMING.has(this.state.kind));
    this.title.textContent = title;
    this.hint.textContent = hint;
    this.hint.hidden = !hint;
    this.note.textContent = note;
    this.note.hidden = !note;
  }

  private mismatch(state: Extract<PanelState, { kind: "mismatch" }>): HTMLElement[] {
    const part = (name: string, value: string) => [el("h3", {}, name), el("pre", {}, value)];
    return [
      el("p", {}, "LeetCode accepted your code, so this is most likely a mistake in our benchmark. No timing was made."),
      ...part("Input", state.input), ...part("Your output", state.got), ...part("Our output", state.want),
    ];
  }

  private result(report: Report, final: boolean): void {
    const { tone, title, hint, note } = report.verdict;
    this.head(CLOUD_FOR[tone], tone, title, hint, note);
    const best = report.rows.find((r) => r.id !== USER)!;
    const mine = report.rows.find((r) => r.id === USER)!;
    this.chosen ||= best.id;
    const page = el("div", { className: "page" });
    const time = drawLine(report, "ms", LINE_WIDTH, (id) => {
      this.view = this.view === "code" && this.chosen === id ? "" : "code";
      this.chosen = id;
      open();
    });
    const tab = (view: View, label: string) => {
      const button = this.button(label, () => {
        this.view = this.view === view ? "" : view;
        if (view === "code") this.chosen = best.id;
        open();
      });
      button.dataset.view = view;
      return button;
    };
    const tabs = el("div", { className: "tabs" },
      // The first result has no memory yet.
      mine.bytes !== undefined && tab("memory", "memory"),
      tab("code", tone === "good" ? "code" : "see our best"),
      tab("report", "full report"),
    );
    const open = () => {
      const { view } = this;
      this.root.classList.toggle("wide", view === "code");
      tabs.querySelectorAll("button").forEach((b) => b.setAttribute("aria-expanded", String(b.dataset.view === view)));
      time.querySelectorAll("[role=button]").forEach((b) => b.setAttribute("aria-expanded", String(view === "code" && b.getAttribute("data-id") === this.chosen)));
      page.hidden = !view;
      page.replaceChildren(...(view === "memory" ? this.memory(report, mine, best) : view === "code" ? this.codePair(report, this.chosen) : view === "report" ? this.fullReport(report, final) : []));
    };
    const parts: Child[] = [
      !final && el("div", { className: "live" }, el("span", {}, "first result, still measuring"), this.bar),
      time,
      ...report.warnings.map((w) => el("p", { className: "warning" }, w)),
      tabs,
      page,
    ];
    this.body.replaceChildren(...parts.filter((c): c is Node | string => Boolean(c)));
    if (this.view === "memory" && mine.bytes === undefined) this.view = "";
    open();
  }

  private memory(report: Report, mine: Row, best: Row): Node[] {
    return [
      el("h3", {}, "Extra memory", el("span", { className: memoryWins(report, mine, best) ? "win" : "" }, memoryVersus(report, mine, best))),
      drawLine(report, "bytes", LINE_WIDTH),
    ];
  }

  private chart(report: Report, metric: Metric): HTMLElement | false {
    const plot = plan(report, metric);
    return plot !== null && el("figure", {},
      this.key(report, metric),
      drawChart(report, plot, metric, CHART_HEIGHT[metric]),
      el("figcaption", {}, el("span", {}, "small input"), el("span", {}, `${plot.maxSize.toLocaleString("en-US")} ${report.unit}`)),
    );
  }

  /** Names the lines, each drawn the way it looks in the graph. */
  private key(report: Report, metric: Metric): HTMLElement {
    const best = report.rows.find((r) => r.id !== USER)!;
    const same = metric === "ms" ? best.versus?.verdict === "same" : sameMemory(report);
    return el("ul", { className: "key" }, ...report.rows.map((r) => {
      const role = r.id === USER ? "mine" : r === best ? `best${same ? " dotted" : ""}` : "other";
      return el("li", {}, el("span", { className: `swatch ${role}` }), r.label);
    }));
  }

  private fullReport(report: Report, final: boolean): Node[] {
    const best = report.rows.find((r) => r.id !== USER)!;
    const mine = report.rows.find((r) => r.id === USER)!;
    const memory = report.table.some((c) => c.bytes !== undefined);
    const parts: Child[] = [
      el("h3", {}, "Time", el("span", {}, timeGrowth(mine))), this.chart(report, "ms"), this.table(report, "ms"),
      memory && el("h3", {}, "Extra memory"), memory && this.chart(report, "bytes"), memory && this.table(report, "bytes"),
      el("h3", {}, "How sure are we?"), el("p", { className: "soft" }, certainty(report, best)),
      ...report.notes.map((n) => el("p", { className: "soft" }, n)),
      final && el("div", { className: "actions" }, this.button("Run again", this.actions.run), this.copy("Copy result", () => asText(report))),
      this.auto(),
    ];
    return parts.filter((c): c is Node => Boolean(c) && typeof c !== "string");
  }

  private codePair(report: Report, id: string): HTMLElement[] {
    const row = report.rows.find((r) => r.id === id)!;
    const mine = report.rows.find((r) => r.id === USER)!;
    const side = (r: Row) => el("div", {}, el("h3", {}, r.label), el("pre", { tabIndex: 0 }, r.code));
    return [el("p", {}, `${row.why ?? ""} Time ${formatOrder(row.time!)}, memory ${formatOrder(row.space!)}.`), el("div", { className: "pair" }, side(mine), side(row))];
  }

  /** One row per input size, one column per solution. */
  private table(report: Report, metric: Metric): HTMLElement {
    const column = (text: string) => {
      const th = el("th", {}, text);
      th.scope = "col";
      return th;
    };
    const cell = (id: string, size: number) => report.table.find((c) => c.id === id && c.size === size);
    const sizes = threeOf([...new Set(report.table.map((c) => c.size))].filter((n) => metric === "ms" || report.table.some((c) => c.size === n && c.bytes !== undefined)), report.size);
    const rows = sizes.map((size) => {
      const name = el("th", {}, size.toLocaleString("en-US"));
      name.scope = "row";
      return el("tr", {}, name, ...report.rows.map((r) => {
        const c = cell(r.id, size);
        const value = c?.[metric];
        const text = value !== undefined ? (metric === "ms" ? formatMs(value) : formatBytes(value)) : c?.status === "ok" ? "\u2013" : c?.status === "skipped" ? "too slow" : (c?.status ?? "");
        return el("td", { className: r.id === USER ? "mine" : value === undefined ? "none" : "" }, text);
      }));
    });
    return el("table", {}, el("thead", {}, el("tr", {}, column(sentence(report.unit)), ...report.rows.map((r) => column(r.label)))), el("tbody", {}, ...rows));
  }

  private copy(label: string, text: () => string): HTMLButtonElement {
    const button = this.button(label, () => {
      navigator.clipboard.writeText(text()).then(
        () => (button.textContent = "Copied"),
        () => (button.textContent = "Copy was blocked"),
      );
      setTimeout(() => (button.textContent = label), 1500);
    });
    return button;
  }
}

function setting(report: Report): string {
  return `${report.title}, ${report.size.toLocaleString("en-US")} ${report.unit}, ${report.rounds} rounds, measured in your browser`;
}

function memoryText(report: Report, you: Row): string {
  const growth = you.spaceGrowth ? `, ${you.spaceGrowth.words}` : "";
  const mine = you.bytes === undefined ? "not measured" : formatBytes(you.bytes) + growth;
  const others = report.rows
    .filter((r) => r.id !== USER && r.bytes !== undefined)
    .map((r) => `${r.label}: ${formatBytes(r.bytes!)}, ${r.space}`);
  return [`${mine}`, ...others].join(". ");
}

function sentence(text: string): string {
  return text[0]!.toUpperCase() + text.slice(1);
}

function timeGrowth(mine: Row): string {
  const words = mine.timeGrowth?.words ?? "";
  return words.startsWith("close") ? `yours grows ${words}`.replace("close to linear", "about linearly").replace("close to quadratic", "about quadratically").replace("close to cubic", "about cubically").replace("grows close to constant", "stays about constant") : "";
}

function memoryVersus(report: Report, mine: Row, best: Row): string {
  if (best.bytes === undefined) return "";
  if (sameMemory(report)) return "same as our best";
  return mine.bytes! > best.bytes ? `${times(mine.bytes! / best.bytes)}x more than our best` : `${times(best.bytes / mine.bytes!)}x less than our best`;
}

function memoryWins(report: Report, mine: Row, best: Row): boolean {
  return best.bytes !== undefined && (sameMemory(report) || mine.bytes! < best.bytes);
}

/** Smallest, middle, and largest. The middle one is the size the verdict uses, when it can be. */
function threeOf(sizes: number[], verdictSize: number): number[] {
  if (sizes.length <= 3) return sizes;
  const middle = sizes.slice(1, -1).includes(verdictSize) ? verdictSize : sizes[Math.floor((sizes.length - 1) / 2)]!;
  return [sizes[0]!, middle, sizes.at(-1)!];
}

function certainty(report: Report, best: Row): string {
  const v = best.versus!;
  const range = `${v.low.toPrecision(3)} to ${v.high.toPrecision(3)}`;
  const end = v.verdict !== "same" ? "" : v.low <= 1 && v.high >= 1 ? " That is too close to call." : " We call a gap this small the same.";
  return `We ran ${report.rounds} rounds in random order. Your code took ${range} times as long as "${best.label}".${end}`;
}

function asText(report: Report): string {
  const rows = report.rows.map((r) => {
    const versus = r.versus ? `, you were ${versusText(r.versus)}` : "";
    return `- ${r.label}: ${formatMs(r.ms)}${r.time ? `, ${r.time}` : r.timeGrowth ? `, measured: ${r.timeGrowth.words}` : ""}${versus}`;
  });
  const you = report.rows.find((r) => r.id === USER)!;
  return [report.headline, ...rows, `Memory: ${memoryText(report, you)}`, setting(report), ...report.warnings, ...report.notes, `Measured with ${NAME}`].join("\n");
}

function mismatchText(state: Extract<PanelState, { kind: "mismatch" }>): string {
  return `${NAME} mismatch on ${state.slug}\nInput: ${state.input}\nAccepted code gave: ${state.got}\nReference gave: ${state.want}`;
}
