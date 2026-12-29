import { checkId, fieldNames, readCheck, readSubmission, readSubmissionId, submitSlug } from "./leetcode-adapter";
import { DEBUG_ATTRIBUTE, PAGE_MESSAGE } from "./config";

/**
 * Runs inside the LeetCode page and only watches. Every entry point is wrapped, so an error
 * here can never reach the page's own code.
 */

const MAX_PENDING = 20;
/** Submission id to key. The id only exists once LeetCode answers, so the key comes first. */
const pending = new Map<string, number>();
let lastKey = 0;

function send(type: string, data: object = {}): void {
  window.postMessage({ source: PAGE_MESSAGE, type, ...data }, window.location.origin);
}

function debug(kind: string, url: string, status: number, text: string): void {
  if (document.documentElement.hasAttribute(DEBUG_ATTRIBUTE)) {
    const path = new URL(url, window.location.href).pathname;
    console.info(`[BigOh Meter] ${kind} ${path} ${status}, fields: ${fieldNames(text)}`);
  }
}

function sawSubmit(key: number, url: string, status: number, response: string): void {
  debug("submit response", url, status, response);
  if (status < 200 || status >= 300) {
    send("dropped", { key });
    return;
  }
  const id = readSubmissionId(response);
  if (!id) {
    send("unreadable", { key });
    return;
  }
  pending.set(id, key);
  if (pending.size > MAX_PENDING) pending.delete(pending.keys().next().value!);
}

function sawCheck(id: string, url: string, status: number, response: string): void {
  const key = pending.get(id);
  if (key === undefined || status < 200 || status >= 300) return;
  const result = readCheck(response);
  if (result === "waiting") return;
  debug("check response", url, status, response);
  pending.delete(id);
  send(result ?? "unreadable", { key });
}

async function watchSubmit(slug: string, url: string, body: Promise<string>, response: Promise<[number, string]>): Promise<void> {
  const key = ++lastKey;
  const sent = await body;
  debug("submit request", url, 0, sent);
  const submission = readSubmission(slug, sent);
  if (!submission) {
    send("unreadable", { key });
    return;
  }
  // Sent before LeetCode answers, so measuring can start right away.
  send("submitted", { key, ...submission });
  try {
    sawSubmit(key, url, ...(await response));
  } catch {
    send("dropped", { key });
  }
}

/** Run our code, and swallow anything it throws. */
function quietly<T>(work: () => T): T | undefined {
  try {
    return work();
  } catch {
    return undefined;
  }
}

function watch(method: string, url: string, body: () => Promise<string>, response: Promise<[number, string]>): void {
  const slug = submitSlug(method, url);
  const id = slug ? null : checkId(url);
  if (slug) {
    watchSubmit(slug, url, body(), response).catch(() => {});
  } else if (id) {
    response.then(([status, text]) => sawCheck(id, url, status, text)).catch(() => {});
  }
}

const matters = (method: string, url: string) => submitSlug(method, url) !== null || checkId(url) !== null;

const pageFetch = window.fetch;
window.fetch = function (this: unknown, ...args: Parameters<typeof fetch>) {
  const [input, init] = args;
  const request = quietly(() => {
    const isRequest = input instanceof Request;
    const url = isRequest ? input.url : String(input);
    const method = init?.method ?? (isRequest ? input.method : "GET");
    if (!matters(method, url)) return undefined;
    // The body has to be copied before the page's request uses it up.
    const copy = isRequest && init?.body == null ? input.clone() : null;
    return { url, method, body: async () => (copy ? copy.text() : new Response(init?.body).text()) };
  });
  const result = pageFetch.apply(this as typeof globalThis, args);
  if (request) {
    quietly(() => {
      const read = result.then(async (r): Promise<[number, string]> => [r.status, await r.clone().text()]);
      read.catch(() => {});
      watch(request.method, request.url, request.body, read);
    });
  }
  return result;
};

const opened = new WeakMap<XMLHttpRequest, { method: string; url: string }>();
const pageOpen = XMLHttpRequest.prototype.open;
const pageSend = XMLHttpRequest.prototype.send;

XMLHttpRequest.prototype.open = function (this: XMLHttpRequest, ...args: unknown[]) {
  quietly(() => opened.set(this, { method: String(args[0]), url: String(args[1]) }));
  return (pageOpen as (...a: unknown[]) => void).apply(this, args);
} as typeof pageOpen;

XMLHttpRequest.prototype.send = function (this: XMLHttpRequest, body?: XMLHttpRequestBodyInit | null) {
  quietly(() => {
    const request = opened.get(this);
    if (!request || !matters(request.method, request.url)) return;
    const read = new Promise<[number, string]>((resolve) => {
      this.addEventListener("load", () => {
        const text = quietly(() => (this.responseType === "json" ? JSON.stringify(this.response) : this.responseText));
        resolve([this.status, text ?? ""]);
      });
    });
    watch(request.method, request.url, async () => (typeof body === "string" ? body : ""), read);
  });
  return pageSend.call(this, body);
};
