import { expect, test } from "vitest";
import { formatOrder } from "../../src/format";

test("squares and cubes are written as such, other powers stay", () => {
  expect(formatOrder("O(n^2)")).toBe("O(n\u00b2)");
  expect(formatOrder("O((m * n)^2)")).toBe("O((m * n)\u00b2)");
  expect(formatOrder("O(n^3)")).toBe("O(n\u00b3)");
  expect(formatOrder("O(1.62^n)")).toBe("O(1.62^n)");
  expect(formatOrder("O(2^n)")).toBe("O(2^n)");
  expect(formatOrder("O(n^2.5)")).toBe("O(n^2.5)");
});
