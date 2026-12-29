import { DEBUG_ATTRIBUTE, PAGE_MESSAGE } from "./config";
import { isSubmitted } from "./leetcode-adapter";
import { Panel } from "./panel";
import { Session } from "./session";
import { DEFAULT_SETTINGS, type Settings, type ToBackground, type ToContent } from "./types";

let settings: Settings = DEFAULT_SETTINGS;

const START_LIMIT_MS = 30_000;

/** False when the extension was reloaded under this open page, which cuts the page off for good. */
async function send(message: ToBackground): Promise<boolean> {
  try {
    await chrome.runtime.sendMessage(message);
    return true;
  } catch {
    return Boolean(chrome.runtime?.id);
  }
}

function save(change: Partial<Settings>): void {
  settings = { ...settings, ...change };
  void chrome.storage.local.set(change);
}

const cancel = () => void send({ to: "background", type: "cancel" });

const session: Session = new Session({
  show: (state) => panel.show(state),
  hide: () => panel.hide(),
  start(run, { slug, code }) {
    void send({ to: "background", type: "visible", visible: !document.hidden });
    void send({ to: "background", type: "run", run, slug, code }).then((connected) => {
      if (!connected) session.measured(run, { kind: "stale" });
    });
    setTimeout(() => session.notStarted(run), START_LIMIT_MS);
  },
  cancel,
  auto: () => settings.auto,
});

const panel = new Panel({
  run: () => session.again(),
  cancel,
  close: () => session.closed(),
  setAuto: (auto) => save({ auto }),
  setCollapsed: (collapsed) => save({ collapsed }),
});

window.addEventListener("message", (event) => {
  const data = event.data as Record<string, unknown> | null;
  if (event.source !== window || event.origin !== location.origin || data?.source !== PAGE_MESSAGE) return;
  const key = Number(data.key);
  switch (data.type) {
    case "submitted":
      if (isSubmitted(data)) session.submitted({ key: data.key, slug: data.slug, lang: data.lang, code: data.code });
      break;
    case "accepted":
      session.accepted(key);
      break;
    case "rejected":
      session.rejected(key);
      break;
    case "dropped":
      session.dropped(key);
      break;
    case "unreadable":
      session.unreadable(key);
      break;
  }
});

chrome.runtime.onMessage.addListener((message: ToContent) => {
  if (message.to === "content") session.measured(message.run, message.state);
});

document.addEventListener("visibilitychange", () => void send({ to: "background", type: "visible", visible: !document.hidden }));
window.addEventListener("pagehide", cancel);

function applySettings(): void {
  document.documentElement.toggleAttribute(DEBUG_ATTRIBUTE, settings.debug);
  panel.configure(settings);
}

void chrome.storage.local.get<Settings>({ ...DEFAULT_SETTINGS }).then((stored) => {
  settings = stored;
  applySettings();
});
chrome.storage.onChanged.addListener((changes) => {
  for (const [key, { newValue }] of Object.entries(changes)) {
    if (key in settings) settings = { ...settings, [key]: newValue };
  }
  applySettings();
});
