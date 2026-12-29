import { isSlug } from "./leetcode-adapter";
import type { PanelState, ToBackground, ToContent, ToOffscreen } from "./types";

let creating: Promise<void> | null = null;
let closing: Promise<void> | null = null;
let slugs: Promise<Set<string>> | null = null;

async function ensureOffscreen(): Promise<void> {
  await closing;
  // hasDocument() is already true while the document loads, so a creation in progress still counts.
  if ((await chrome.offscreen.hasDocument()) && !creating) return;
  creating ??= chrome.offscreen
    .createDocument({
      url: "offscreen.html",
      reasons: [chrome.offscreen.Reason.WORKERS],
      justification: "Runs Python in a worker to time the submitted code on this computer.",
    })
    .finally(() => (creating = null));
  await creating;
}

/** For messages that only matter when the offscreen document exists. */
async function tellOffscreen(message: ToOffscreen): Promise<void> {
  if (await chrome.offscreen.hasDocument()) await chrome.runtime.sendMessage(message).catch(() => {});
}

function toTab(tab: number, run: number, state: PanelState): void {
  const message: ToContent = { to: "content", run, state };
  chrome.tabs.sendMessage(tab, message).catch(() => {});
}

async function hasPack(slug: string): Promise<boolean> {
  slugs ??= fetch(chrome.runtime.getURL("packs/index.json"))
    .then((r) => r.json() as Promise<string[]>)
    .then((list) => new Set(list));
  return isSlug(slug) && (await slugs).has(slug);
}

async function handle(message: ToBackground, tab: number | undefined): Promise<void> {
  if (message.type === "state") {
    if (tab === undefined) toTab(message.tab, message.run, message.state);
    return;
  }
  if (message.type === "idle") {
    if (tab === undefined) closing = chrome.offscreen.closeDocument().catch(() => {}).finally(() => (closing = null));
    return;
  }
  if (tab === undefined) return;
  switch (message.type) {
    case "run":
      if (await hasPack(message.slug)) {
        try {
          await ensureOffscreen();
          const run: ToOffscreen = { to: "offscreen", type: "run", tab, run: message.run, slug: message.slug, code: message.code };
          await chrome.runtime.sendMessage(run);
        } catch (e) {
          toTab(tab, message.run, { kind: "error", message: `Could not start Python. ${String(e)}` });
        }
      } else {
        toTab(tab, message.run, { kind: "no-pack" });
      }
      break;
    case "cancel":
      await tellOffscreen({ to: "offscreen", type: "cancel", tab });
      break;
    case "visible":
      await tellOffscreen({ to: "offscreen", type: "visible", tab, visible: message.visible });
      break;
  }
}

chrome.runtime.onMessage.addListener((message: ToBackground, sender) => {
  if (message.to === "background") void handle(message, sender.tab?.id);
});

chrome.tabs.onRemoved.addListener((tab) => void tellOffscreen({ to: "offscreen", type: "cancel", tab }));
