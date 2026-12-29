import { expect, test, vi } from "vitest";
import { Session } from "../../src/session";
import type { PanelState, Report } from "../../src/types";

const report = {} as Report;
const early: PanelState = { kind: "early", report };
const result: PanelState = { kind: "result", report };
const crash: PanelState = { kind: "crash", message: "IndexError" };
const code = (key: number, lang = "python3") => ({ key, slug: "two-sum", lang, code: "x" });

function setup(auto = true) {
  const shown: string[] = [];
  const effects = { show: (s: PanelState) => void shown.push(s.kind), hide: vi.fn(), start: vi.fn(), cancel: vi.fn(), auto: () => auto };
  return { session: new Session(effects), shown, ...effects };
}

test("a result that is ready first waits for Accepted", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.measured(1, early);
  session.measured(1, result);
  expect(shown).toEqual(["loading", "judging"]);
  session.accepted(1);
  expect(shown).toEqual(["loading", "judging", "result"]);
});

test("an early result shows at Accepted, then the final one replaces it", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.measured(1, early);
  session.accepted(1);
  session.measured(1, result);
  expect(shown).toEqual(["loading", "early", "result"]);
});

test("rejected code is stopped and its result is never shown", () => {
  const { session, shown, cancel } = setup();
  session.submitted(code(1));
  session.measured(1, early);
  session.rejected(1);
  session.measured(1, result);
  expect(cancel).toHaveBeenCalledOnce();
  expect(shown).toEqual(["loading", "rejected"]);
});

test("an error shows at once and stays after a rejection", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.measured(1, crash);
  session.rejected(1);
  expect(shown).toEqual(["loading", "crash"]);
});

test("late messages from an older submission are ignored", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.submitted(code(2));
  session.measured(1, result);
  session.accepted(1);
  expect(shown).toEqual(["loading", "loading"]);
  session.accepted(2);
  session.measured(2, result);
  expect(shown.at(-1)).toBe("result");
});

test("a closed panel stays closed when the verdict arrives", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.closed();
  session.measured(1, { kind: "cancelled" });
  session.accepted(1);
  expect(shown).toEqual(["loading"]);
});

test("with automatic runs off, nothing starts until asked", () => {
  const { session, shown, start } = setup(false);
  session.submitted(code(1));
  expect(start).not.toHaveBeenCalled();
  session.accepted(1);
  session.again();
  expect(shown).toEqual(["ready", "loading"]);
  expect(start).toHaveBeenCalledOnce();
});

test("other languages are named after Accepted and never started", () => {
  const { session, shown, start } = setup();
  session.submitted(code(1, "java"));
  session.accepted(1);
  expect(shown).toEqual(["language"]);
  expect(start).not.toHaveBeenCalled();
});

test("a run that never starts says so, and a late result still shows", () => {
  const { session, shown } = setup();
  session.submitted(code(1));
  session.accepted(1);
  session.notStarted(1);
  session.measured(1, result);
  session.notStarted(1);
  expect(shown).toEqual(["loading", "slow-start", "result"]);
});
