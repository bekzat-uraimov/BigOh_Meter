import { expect, test } from "vitest";
import { spring } from "../../src/spring";

test("springs settle, also with the longest allowed step", () => {
  for (const [stiffness, damping] of [[520, 34], [420, 7], [90, 15]] as const) {
    const s = { value: 0, speed: 3.4 };
    for (let i = 0; i < 600; i++) spring(s, 1, stiffness, damping, 1 / 60);
    expect(s.value).toBeCloseTo(1, 2);
  }
});
