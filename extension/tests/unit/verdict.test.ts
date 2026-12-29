import { expect, test } from "vitest";
import { verdict } from "../../src/report";
import { compare } from "../../src/stats";
import { USER, type Row } from "../../src/types";

const row = (id: string, ms: number, mine: number): Row =>
  ({ id, label: id, code: "", ms, versus: id === USER ? undefined : compare([mine, mine, mine], [ms, ms, ms])! });

const judge = (mine: number, best: number, slow: number, slowsDown = false) =>
  verdict([row(USER, mine, mine), row("best", best, mine), row("slow", slow, mine)].sort((a, b) => a.ms - b.ms), slowsDown);

test.each([
  ["as fast as the best", 1, 1, 100, "good", "Yay! As fast as our best"],
  ["faster than the best", 1, 2, 100, "good", "Yay! You beat our best"],
  ["a little slower", 1.2, 1, 19, "good", "Yay! That's fast"],
  ["just on the fast side of halfway", 9.5, 1, 100, "good", "Yay! That's fast"],
  ["just past halfway, far ahead of the slow one", 11, 1, 100, "close", "Good start"],
  ["a small gap, past halfway", 1.6, 1, 2, "close", "Good start"],
  ["a little ahead of the slow one", 50, 1, 100, "bad", "There's a faster way"],
  ["as slow as the slow one", 100, 1, 100, "bad", "There's a faster way"],
])("%s", (_, mine, best, slow, tone, title) => {
  expect(judge(mine, best, slow)).toMatchObject({ tone, title });
});

test("what is left to gain is always stated", () => {
  expect(judge(1.2, 1, 19).note).toBe("You can do even better: our best is 1.2x faster.");
  expect(judge(100, 1, 100).note).toBe("Our best is 100x faster.");
  expect(judge(1, 1, 100).note).toBe("");
});

test("fast now but slowing down faster is not green", () => {
  expect(judge(1, 1, 100, true).tone).toBe("close");
});
