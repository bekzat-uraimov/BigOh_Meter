import { PYTHON, type Submission, type Submitted } from "./leetcode-adapter";
import type { PanelState } from "./types";

type Verdict = "waiting" | "accepted" | "rejected";

interface Effects {
  show(state: PanelState): void;
  hide(): void;
  start(run: number, submission: Submission): void;
  cancel(): void;
  auto(): boolean;
}

/** These depend on the code being right, so they wait for LeetCode's verdict. */
const NEEDS_VERDICT = new Set<PanelState["kind"]>(["early", "result", "mismatch", "timeout"]);
/** These already explain why there is no result, so a rejection adds nothing. */
const FINAL_ANYWAY = new Set<PanelState["kind"]>(["crash", "error", "no-pack", "cancelled", "stale"]);

/**
 * Joins two things that finish in any order: our measurement, which starts at Submit, and
 * LeetCode's verdict. A speed result is only shown for accepted code.
 */
export class Session {
  private submission: Submitted | null = null;
  private verdict: Verdict = "waiting";
  private held: PanelState | null = null;
  private shown: PanelState["kind"] | null = null;
  private run = 0;
  private active = false;

  constructor(private effects: Effects) {}

  submitted(submission: Submitted): void {
    this.stop();
    this.submission = submission;
    this.verdict = "waiting";
    this.shown = null;
    if (submission.lang === PYTHON && this.effects.auto()) this.start();
    else this.effects.hide();
  }

  accepted(key: number): void {
    if (this.submission?.key !== key) return;
    this.verdict = "accepted";
    if (this.submission.lang !== PYTHON) this.show({ kind: "language", lang: this.submission.lang });
    else if (this.held) this.show(this.held);
    else if (!this.active && !this.shown) this.show({ kind: "ready", slug: this.submission.slug });
    this.held = null;
  }

  rejected(key: number): void {
    if (this.submission?.key !== key) return;
    this.verdict = "rejected";
    const measured = this.shown !== null && !FINAL_ANYWAY.has(this.shown);
    this.stop();
    if (measured) this.show({ kind: "rejected" });
  }

  /** LeetCode refused the request, for example because of its rate limit. */
  dropped(key: number): void {
    if (this.submission?.key !== key) return;
    this.forget();
    this.effects.hide();
  }

  unreadable(key: number): void {
    if (this.submission && key < this.submission.key) return;
    this.forget();
    this.show({ kind: "unreadable" });
  }

  again(): void {
    if (this.submission) this.start();
  }

  closed(): void {
    this.stop();
    this.shown = "cancelled";
  }

  measured(run: number, state: PanelState): void {
    if (!this.active || run !== this.run) return;
    if (state.kind !== "running" && state.kind !== "early") this.active = false;
    if (this.verdict === "waiting" && NEEDS_VERDICT.has(state.kind)) {
      this.held = state;
      if (state.kind !== "early") this.show({ kind: "judging" });
    } else {
      this.show(state);
    }
  }

  notStarted(run: number): void {
    if (this.active && run === this.run && this.shown === "loading") this.show({ kind: "slow-start" });
  }

  private start(): void {
    this.held = null;
    this.active = true;
    this.show({ kind: "loading" });
    this.effects.start(++this.run, this.submission!);
  }

  private stop(): void {
    if (this.active) this.effects.cancel();
    this.active = false;
    this.held = null;
  }

  private forget(): void {
    this.stop();
    this.submission = null;
  }

  private show(state: PanelState): void {
    this.shown = state.kind;
    this.effects.show(state);
  }
}
