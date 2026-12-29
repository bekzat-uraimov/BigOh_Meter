/// <reference lib="webworker" />

interface PyodideModule {
  loadPyodide(options: { indexURL: string }): Promise<{
    runPython(code: string): unknown;
  }>;
}

// User code has no reason to reach the browser. The page policy also blocks network access.
const HIDE_BROWSER = `
import sys
for _name in [m for m in sys.modules if m.split(".")[0] in ("js", "pyodide_js", "pyodide", "_pyodide", "_pyodide_core")]:
    sys.modules[_name] = None
for _name in ("js", "pyodide_js"):
    sys.modules[_name] = None
sys.meta_path[:] = [f for f in sys.meta_path if type(f).__name__ != "JsFinder"]
handle
`;

async function start(): Promise<(message: string) => string> {
  const vendor = new URL("./vendor/pyodide/", self.location.href).href;
  const { loadPyodide } = (await import(`${vendor}pyodide.mjs`)) as PyodideModule;
  const [python, harness] = await Promise.all([
    loadPyodide({ indexURL: vendor }),
    fetch(new URL("./python/harness.py", self.location.href)).then((r) => r.text()),
  ]);
  python.runPython(harness);
  return python.runPython(HIDE_BROWSER) as (message: string) => string;
}

const ready = start();

self.onmessage = async (event: MessageEvent<{ id: number; message: object }>) => {
  const { id, message } = event.data;
  try {
    const handle = await ready;
    self.postMessage({ id, reply: handle(JSON.stringify(message)) });
  } catch (e) {
    // Python itself handles its exceptions, so this means the interpreter is gone.
    self.postMessage({ id, crash: String(e).slice(0, 300) });
  }
};
