/**
 * Everything that knows how LeetCode's requests look. If LeetCode changes, change this file
 * and the fixtures in tests/fixtures.
 */

export const PYTHON = "python3";
export const MAX_CODE = 100 * 1024;
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const SUBMIT = /^\/problems\/([^/]+)\/submit\/?$/;
const CHECK = /^\/submissions\/detail\/(\d+)\/(?:v\d+\/)?check\/?$/;

export interface Submission {
  slug: string;
  lang: string;
  code: string;
}

export type CheckResult = "waiting" | "accepted" | "rejected";

/** A submission as the page hook announces it. The key ties the later verdict to it. */
export interface Submitted extends Submission {
  key: number;
}

function path(url: string): string {
  return new URL(url, "https://leetcode.com").pathname;
}

function object(text: string): Record<string, unknown> | null {
  try {
    const value: unknown = JSON.parse(text);
    return value && typeof value === "object" && !Array.isArray(value) ? (value as Record<string, unknown>) : null;
  } catch {
    return null;
  }
}

export function submitSlug(method: string, url: string): string | null {
  const slug = method.toUpperCase() === "POST" ? SUBMIT.exec(path(url))?.[1] : undefined;
  return slug && SLUG.test(slug) ? slug : null;
}

export function checkId(url: string): string | null {
  return CHECK.exec(path(url))?.[1] ?? null;
}

export function readSubmission(slug: string, body: string): Submission | null {
  const data = object(body);
  if (typeof data?.lang !== "string" || typeof data.typed_code !== "string") return null;
  return { slug, lang: data.lang, code: data.typed_code };
}

/** The id is a number here and a string in the check response, so always use a string. */
export function readSubmissionId(response: string): string | null {
  const id = object(response)?.submission_id;
  return typeof id === "number" || (typeof id === "string" && /^\d+$/.test(id)) ? String(id) : null;
}

export function readCheck(response: string): CheckResult | null {
  const data = object(response);
  if (typeof data?.state !== "string") return null;
  if (data.state !== "SUCCESS") return "waiting";
  if (typeof data.status_msg !== "string") return null;
  return data.status_msg === "Accepted" ? "accepted" : "rejected";
}

/** Messages from the page can be forged, so check everything again before using one. */
export function isSubmitted(value: unknown): value is Submitted {
  if (!value || typeof value !== "object") return false;
  const v = value as Record<string, unknown>;
  return (
    isSlug(v.slug) &&
    typeof v.lang === "string" &&
    /^[a-z0-9+#]{1,20}$/.test(v.lang) &&
    typeof v.code === "string" &&
    v.code.length > 0 &&
    new Blob([v.code]).size <= MAX_CODE &&
    Number.isSafeInteger(v.key)
  );
}

export function isSlug(value: unknown): value is string {
  return typeof value === "string" && value.length <= 120 && SLUG.test(value);
}

/** Field names only, never values, for the debug log. */
export function fieldNames(text: string): string {
  const data = object(text);
  return data ? Object.keys(data).join(", ") : "not a JSON object";
}
