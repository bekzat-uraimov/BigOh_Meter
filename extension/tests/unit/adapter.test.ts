import { expect, test } from "vitest";
import { checkId, isSubmitted, MAX_CODE, readCheck, readSubmission, readSubmissionId, submitSlug } from "../../src/leetcode-adapter";
import accepted from "../fixtures/accepted.json";
import run from "../fixtures/run.json";
import wrong from "../fixtures/wrong-answer.json";

const text = JSON.stringify;

test("reads the captured accepted submission", () => {
  const { submit, check } = accepted;
  const slug = submitSlug(submit.method, submit.url)!;
  const id = readSubmissionId(text(submit.response));

  expect(slug).toBe("two-sum");
  expect(readSubmission(slug, text(submit.body))).toEqual({ slug, lang: "python3", code: submit.body.typed_code });
  expect(id).toBe("1000000001");
  expect(checkId(check.url)).toBe(id);
  expect(check.responses.map((r) => readCheck(text(r)))).toEqual(["waiting", "waiting", "waiting", "accepted"]);
});

test("accepts the check address with and without a version", () => {
  expect(checkId("/submissions/detail/12/check/")).toBe("12");
  expect(checkId("https://leetcode.com/submissions/detail/12/v2/check/")).toBe("12");
  expect(checkId("/submissions/detail/12/")).toBeNull();
});

test("a wrong answer is rejected", () => {
  expect(readCheck(text(wrong.check.responses.at(-1)))).toBe("rejected");
});

test("the Run button is ignored", () => {
  expect(submitSlug(run.submit.method, run.submit.url)).toBeNull();
  expect(checkId(run.check.url)).toBeNull();
});

test("missing or renamed fields give null", () => {
  expect(readSubmission("two-sum", '{"lang":"python3"}')).toBeNull();
  expect(readSubmission("two-sum", "not json")).toBeNull();
  expect(readSubmissionId('{"id":1}')).toBeNull();
  expect(readCheck('{"state":"SUCCESS"}')).toBeNull();
  expect(readCheck("[]")).toBeNull();
});

test("forged messages are refused", () => {
  const good = { key: 1, slug: "two-sum", lang: "python3", code: "x" };
  expect(isSubmitted(good)).toBe(true);
  for (const bad of [
    null, "text", { ...good, slug: "../secret" }, { ...good, slug: 1 }, { ...good, key: "1" },
    { ...good, lang: "<b>" }, { ...good, code: "" }, { ...good, code: "é".repeat(MAX_CODE / 2 + 1) },
  ]) {
    expect(isSubmitted(bad)).toBe(false);
  }
});
