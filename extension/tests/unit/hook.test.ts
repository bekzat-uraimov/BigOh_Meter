import { beforeEach, expect, test, vi } from "vitest";
import accepted from "../fixtures/accepted.json";

const posted: Record<string, unknown>[] = [];
let respond: (url: string) => Response;
let pageFetch: ReturnType<typeof vi.fn>;

class FakeXhr {
  open() {}
  send() {}
}

beforeEach(async () => {
  vi.resetModules();
  posted.length = 0;
  pageFetch = vi.fn((url: string) => Promise.resolve(respond(url)));
  const page = { fetch: pageFetch, location: { origin: "https://leetcode.com", href: "https://leetcode.com/" }, postMessage: (m: Record<string, unknown>) => posted.push(m) };
  vi.stubGlobal("window", page);
  vi.stubGlobal("document", { documentElement: { hasAttribute: () => false } });
  vi.stubGlobal("XMLHttpRequest", FakeXhr);
  await import("../../src/page-hook");
});

const settle = () => new Promise((resolve) => setTimeout(resolve, 5));

async function submit(responseText: string) {
  respond = () => new Response(responseText);
  const response = await window.fetch(accepted.submit.url, { method: "POST", body: JSON.stringify(accepted.submit.body) });
  return response.json() as Promise<unknown>;
}

test("the page still reads its own responses, and the code is sent on", async () => {
  expect(await submit(JSON.stringify(accepted.submit.response))).toEqual(accepted.submit.response);
  await settle();
  for (const r of accepted.check.responses) {
    respond = () => new Response(JSON.stringify(r));
    expect(await (await window.fetch(accepted.check.url)).json()).toEqual(r);
    await settle();
  }

  expect(posted.map((m) => m.type)).toEqual(["submitted", "accepted"]);
  expect(posted[1]).toMatchObject({ key: 1 });
  expect(posted[0]).toMatchObject({ slug: "two-sum", key: 1, code: accepted.submit.body.typed_code });
});

test("a Request object keeps its body for the page", async () => {
  let sent = "";
  pageFetch.mockImplementation(async (r: Request) => {
    sent = await r.text();
    return new Response(JSON.stringify(accepted.submit.response));
  });
  await window.fetch(new Request("https://leetcode.com/problems/two-sum/submit/", { method: "POST", body: JSON.stringify(accepted.submit.body) }));
  await settle();
  expect(JSON.parse(sent)).toEqual(accepted.submit.body);
  expect(posted.map((m) => m.type)).toEqual(["submitted"]);
});

test("a response we cannot read is reported and does not break the page", async () => {
  expect(await submit('{"new_name":1}')).toEqual({ new_name: 1 });
  await settle();
  expect(posted.at(-1)!.type).toBe("unreadable");
});

test("the page is unaffected when our own code throws", async () => {
  window.postMessage = () => {
    throw new Error("broken");
  };
  expect(await submit(JSON.stringify(accepted.submit.response))).toEqual(accepted.submit.response);
});

test("a network error reaches the page unchanged", async () => {
  pageFetch.mockImplementation(() => Promise.reject(new TypeError("offline")));
  await expect(window.fetch(accepted.submit.url, { method: "POST", body: "{}" })).rejects.toThrow("offline");
  await settle();
  expect(posted.at(-1)!.type).toBe("unreadable");
});

test("the code is sent on before LeetCode answers, and a refusal is reported", async () => {
  let answer: (r: Response) => void = () => {};
  pageFetch.mockImplementation(() => new Promise<Response>((resolve) => (answer = resolve)));
  const sent = window.fetch(accepted.submit.url, { method: "POST", body: JSON.stringify(accepted.submit.body) });
  await settle();
  expect(posted.map((m) => m.type)).toEqual(["submitted"]);
  answer(new Response("{}", { status: 429 }));
  await sent;
  await settle();
  expect(posted.map((m) => m.type)).toEqual(["submitted", "dropped"]);
});
