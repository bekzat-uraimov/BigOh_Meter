# PLAN: LeetCode benchmark extension

Name: **BigOh Meter**. Repo: `BigOh_Meter`. Use `bigoh-meter` where only lowercase is allowed, such as `package.json`. This file is the source of truth for Claude Code.

## How to run this plan: unattended, overnight

I am asleep. Nobody will answer questions. Do not ask any, and do not wait for approval. When this plan does not settle something, pick the simplest option that fits it, write it in `DECISIONS.md`, and continue.

### Tonight's scope

Phases 0 to 5, in order. Phase 5 is drafts only. **Do not start Phases 6 and 7.** Working and tested matters more than the number of packs. If time runs out during Phase 4, a smaller number of passing packs is a good result.

### Start and resume

1. If `PROGRESS.md` exists, read it and `git log`, then continue from the first unfinished item. Never restart finished work.
2. If it does not exist, run `git init` if this is not already a git repo, commit this plan, then create `PROGRESS.md`, `DECISIONS.md`, `MORNING.md`, and a short `CLAUDE.md` that lists the project commands and says to read `PROGRESS.md` first.
3. After every finished item, update `PROGRESS.md` and commit. The run may be cut off at any moment, so the last commit must always build and pass its tests.
4. Reread the section of this plan for a phase before starting that phase, and after any context compaction.

### Gates

Each gate item ends in one of three states, recorded in `PROGRESS.md`:

- **PASS**: a command proved it. Save the output in `evidence/phase-N/`.
- **FAIL**: tried and not met. Write the real numbers and what was tried.
- **WAITING FOR ME**: only I can do it. Write the exact steps in `MORNING.md`.

Rules:

- Never change a gate's threshold, skip or delete a failing test, hardcode an expected result, or rerun until a lucky pass and report only that one. Report every counted run.
- Never report something as working if it was not run.
- Provide `npm run check` (types, lint, unit tests, Python tests, build) and `npm run gate -- N` (the measurable items of phase N).

### When something fails

- Make up to five different attempts at one problem. Then mark it FAIL, write down what was learned, and move to the next work that does not depend on it.
- **Pyodide will not start in the worker:** use the sandboxed page fallback in section 9. If that fails too, build Phase 1 in Node with Pyodide, do the pack work, and put this first in `MORNING.md`.
- **The first two gate items of Phase 1 fail after five attempts:** do not loosen them. Continue with the panel and with pack correctness, which do not depend on timing. Put it first in `MORNING.md`, and say in the README that the timing results are not reliable yet.
- **`VERIFY` items** are assumptions. Test each one. If it is false, use the fallback given next to it, or the simplest alternative.

### Limits

- Work only inside this project folder. No `sudo`, and no changes to system settings or other projects.
- Allowed dependencies: `pyodide`, `typescript`, `esbuild`, `eslint`, `vitest`, `playwright`, type packages, `pytest`, `jsonschema`. Nothing else ships inside the extension. Pin versions and commit the lock files.
- Do not open, fetch, search, or log in to leetcode.com. Do not use my browser or its profile. Playwright uses its own Chromium and the local fake page.
- Do not push to GitHub, create accounts, publish, or upload anything.
- Never commit cookies, tokens, or account data.
- **Never run other work while timing.** No subagents, builds, or tests may run during a timing gate, because they would spoil the numbers. Subagents are fine for writing packs.

### Before finishing

1. Run `npm run check` and every gate one last time from a clean clone of the repo in a temporary folder inside the project.
2. Read your own diff as a strict reviewer. Fix real problems. Remove throwaway code and unused files.
3. `DECISIONS.md` explains, for every phase, what was decided, what else was considered, and why. Use plain words. I need to explain every decision in an interview.
4. `MORNING.md` fits on one page: what works, what failed with numbers, how many packs passed, how to load the extension in Chrome, and what I must do by hand, most important first.
5. Print the final gate table from `PROGRESS.md`.

## 1. Goal

When a Python submission on LeetCode is Accepted, the extension runs that code in the user's browser against bundled reference solutions, on the same inputs, and shows a report of relative speed, memory, and growth.

Why: LeetCode's runtime percentile changes when the same code is submitted again. Running every solution on one machine, with repeats, gives a comparison the user can trust.

### In scope for version 1

- Chrome, Manifest V3
- Python 3 submissions only
- 10 free problems first (section 6), then up to 150 (Phase 4)
- Everything runs locally. No server, no account, no analytics

### Out of scope for version 1

- Java and C++ (Phase 6, not tonight, but the pack format supports them from day one)
- JavaScript
- Tree, linked list, graph, and design-a-class problems (added in Phase 4)
- Percentiles against real users (section 11)
- Any AI call at runtime

## 2. Flow

1. The user clicks Submit on a LeetCode problem page.
2. `page-hook.js` sees the page's own submit request and keeps the code, language, and slug in memory.
3. It sees the page's own result response. If the status is Accepted and the language is Python 3, it sends a message to the content script.
4. The content script validates the message and sends it to the service worker.
5. The service worker checks that a problem pack exists. If not, the panel says "No benchmark for this problem yet" and stops.
6. The service worker opens an offscreen document, which starts a Web Worker running Pyodide.
7. The worker checks correctness, then times all solutions, then measures memory.
8. Progress and the final result go back to the content script, which draws the panel.

## 3. Architecture

| Part | Runs in | Job |
|---|---|---|
| `page-hook.ts` | LeetCode page, MAIN world | Observe submit and result responses |
| `content.ts` | LeetCode page, isolated world | Validate messages, draw the panel in a shadow root |
| `background.ts` | Service worker | Route messages, manage the offscreen document, one job at a time |
| `offscreen.ts` | Offscreen document | Own the benchmark worker, kill it on timeout |
| `bench.worker.ts` | Web Worker | Load Pyodide, run `harness.py` |
| `harness.py` | Pyodide | Timing, memory, correctness. No browser code, so it also runs in normal CPython |
| `stats.ts` | Offscreen document | Ratios, confidence intervals, growth, verdicts |

The harness returns raw samples. `stats.ts` turns them into verdicts. Keep them separate so statistics can be tested with fake data.

### Permissions

- `offscreen`, `storage`
- Content script match: `https://leetcode.com/problems/*`
- Nothing else

### Repo layout

```
BigOh_Meter/
  PLAN.md
  DECISIONS.md    why each choice was made
  PROGRESS.md     state of every gate item, used to resume
  MORNING.md      one-page summary for me
  CLAUDE.md
  evidence/       saved gate output
  extension/
    manifest.json
    src/            page-hook, content, background, offscreen, bench.worker, stats, types
    python/         harness.py, prelude.py
    vendor/pyodide/ copied from the pinned npm package at build time, not committed
    tests/          vitest unit tests, Playwright end-to-end tests, fixtures
  packs/
    two-sum/        pack.json, generator.py, solutions/python/*.py
  pipeline/         Python tools that validate and bundle packs
```

Tools: TypeScript (strict), esbuild, Vitest, Playwright, pytest, uv. No UI framework.

## 4. Reading the submission

This cannot be verified tonight, because it needs my account. Build against the shapes below, with hand-written fixtures. Mark the real submission WAITING FOR ME. Expected shapes:

- Submit: `POST /problems/<slug>/submit/`, with a body containing `lang`, `question_id`, `typed_code`, and a response containing `submission_id`
- Result: the page polls `/submissions/detail/<id>/check/` until `state` is `SUCCESS`. Accepted is `status_msg: "Accepted"`
- The Run button uses a different route. Ignore it

Rules:

- Wrap `fetch` and `XMLHttpRequest` only to observe. Read from a cloned response. Return the original untouched. If our code throws, the page must still work.
- Match submit to result by submission id.
- LeetCode moves between problems without a page reload, so take the slug from the request URL, not from page load.
- Messages from the page can be forged. The content script checks shape, types, slug format, and size (max 100 KB of code).
- Keep all LeetCode-specific parsing in one file, `leetcode-adapter.ts`, with saved fixtures that have account data removed. When LeetCode changes, only this file should change.
- Parse defensively. A missing or renamed field gives the "could not read submission" state, never a crash.
- Add a debug setting, off by default. When on, it logs the path, status, and field names of the matched requests to the console, without values. If the real site differs from the fixtures, I can paste that log and fix it quickly.

## 5. Problem pack

`pack.json`:

```json
{
  "schema": 1,
  "checked": false,
  "slug": "two-sum",
  "number": 1,
  "method": "twoSum",
  "kind": "function",
  "params": [{"name": "nums", "type": "int[]"}, {"name": "target", "type": "int"}],
  "returns": "int[]",
  "result": "return",
  "compare": "sorted_list",
  "sizes": [100, 300, 1000, 3000, 10000, 100000],
  "solutions": [
    {"id": "standard", "label": "Hash map", "files": {"python": "solutions/python/standard.py"}, "time": "O(n)", "space": "O(n)"},
    {"id": "optimized", "label": "Tuned hash map", "files": {"python": "solutions/python/optimized.py"}, "time": "O(n)", "space": "O(n)"},
    {"id": "brute", "label": "Brute force", "files": {"python": "solutions/python/brute.py"}, "time": "O(n^2)", "space": "O(1)", "maxSize": 1000}
  ],
  "baseline": "standard",
  "why": {"brute": "It checks every pair, so doubling the input makes it about four times slower."}
}
```

- `kind`: `function`, or `design` for class problems, where the input is a list of operations and arguments
- `params` and `returns` use language-neutral types: `int`, `int[]`, `int[][]`, `string`, `ListNode`, `TreeNode`, and so on. Each language runner converts them. Conversion is never included in the time
- `files` has one entry per language. Python is required, Java and C++ are optional until Phase 6
- `result`: `return`, or `arg:<name>` for problems that change an argument in place
- `compare`: `exact`, `sorted_list`, `sorted_nested`, `float`, or `custom:<function>` in `generator.py`
- `maxSize` keeps slow solutions off large inputs. It must still leave at least three sizes, or growth cannot be measured
- `time` and `space` are checked labels, shown to the user as facts. `space` counts the returned output but not the input, so it matches what we measure

`generator.py` exposes `cases(size, seed)`, which returns a list of argument lists. Rules:

- Values must be plain JSON, so the same inputs can go to a Java or C++ runner later.
- The same size and seed always give the same input.
- Inputs stay inside the problem's published constraints.
- Each size includes a random case and a worst case for the standard solution. For Two Sum, the pair is at the end.
- An `edge_cases()` function returns small tricky inputs used only for correctness.

Solutions are written from scratch for this project, using the same `class Solution` signature the user writes.

## 6. The first 10 problems

| # | Slug | Why it is here |
|---|---|---|
| 1 | two-sum | Any index order is valid |
| 3 | longest-substring-without-repeating-characters | String input |
| 11 | container-with-most-water | O(n) time and O(1) space |
| 15 | 3sum | O(n^2) standard solution, nested unordered output |
| 53 | maximum-subarray | Small constant factors |
| 121 | best-time-to-buy-and-sell-stock | Very fast code, a hard timing case |
| 217 | contains-duplicate | Built-in set against sorting |
| 238 | product-of-array-except-self | Memory differences |
| 242 | valid-anagram | Two string inputs |
| 347 | top-k-frequent-elements | Heap, sort, and bucket solutions |

Write method names and constraints from what you know. Do not check the live site. Set `"checked": false` in `pack.json`, and list these packs in `MORNING.md` as unchecked. If unsure of a constraint, choose the narrower input range.

## 7. Measurement method

This is the core of the project. Follow it exactly at first. If a Phase 1 gate fails, you may improve the method, for example with longer samples or more blocks. Record each change with before and after numbers.

### Setup

- Load `prelude.py` first. It provides the names LeetCode makes available without imports, such as `List`, `Optional`, `Counter`, `defaultdict`, `deque`, `heapq`, `bisect`, `math`, and `lru_cache`.
- Run each solution in its own fresh namespace. Make a new `Solution()` for every call.
- Rebuild the namespace for each timing block, so module-level caches cannot carry over.

### Correctness first

- Run edge cases and the smallest size. Compare the user's output with the baseline's.
- If they differ, show the failing input and no timing. The likely causes are a bug in our pack or a missing prelude name, so word the message that way. LeetCode already accepted the code.

### Time

Chrome limits timers to 100 microseconds unless the page is cross-origin isolated, which allows 5: https://developer.chrome.com/blog/cross-origin-isolated-hr-timers

- **VERIFY** that setting `cross_origin_embedder_policy` and `cross_origin_opener_policy` in the manifest makes `crossOriginIsolated` true in the worker. If it does not, continue. The 20 ms rule below covers it.
- Calibrate: repeat calls until one sample takes at least 20 ms. Use that call count for the solution at that size.
- Make fresh copies of the inputs before the timer starts, because some solutions change their input. Never include copying in the time.
- Run `gc.collect()` before each sample and disable garbage collection during it.
- Discard one warm-up sample per solution.
- Run in blocks. Each block has one sample of every solution, in a new random order. Aim for 15 blocks, with a minimum of 7.
- Stop starting new blocks after 20 seconds in total. Abort a call that passes 5 seconds by ending the worker, and record "too slow at this size". Then start a new worker, reload Pyodide, and continue with the sizes and solutions that are left.
- Measure the size used for the graph first, then the sizes needed for growth, then the rest.
- Pause while the LeetCode tab is hidden. Browsers slow hidden pages.

### Comparing two solutions

- For each block, compute user time divided by baseline time. Report the median of those ratios.
- Compute a 95% bootstrap interval of the median with 2,000 resamples and a fixed seed.
- Verdict:
  - **No clear difference** if the interval includes 1.0, or the median is between 0.95 and 1.05
  - **Faster** or **Slower** otherwise
- If the interval is wider than 30% of the median, add "Noisy run. Close other apps and try again."

### Growth

- Fit a line to log(time) against log(size), using the largest three sizes that ran.
- Turn the exponent into words. Show the exponent itself only in the details view.

| Exponent | Words |
|---|---|
| Below 0.2 | close to constant |
| 0.8 to 1.25 | close to linear |
| 1.75 to 2.25 | close to quadratic |
| 2.75 to 3.25 | close to cubic |
| Anything else | "grew about 5x when the input grew 10x", using the real numbers |

- Never print Big-O for the user's code as a fact. Reference solutions show their checked label, such as O(n). The user's code shows "Measured: close to linear".
- Do not claim to tell O(n) from O(n log n), or O(1) from O(log n). They are too close at these sizes.
- If the user's growth is clearly worse than the baseline's, say so: "Your code slows down faster than the hash map solution as the input grows."
- With fewer than three sizes, show no growth result.

### Memory

- Measure in a separate run, because `tracemalloc` slows the code.
- Build the input first, start `tracemalloc`, call once, and record the peak.
- Measure at the same three sizes used for growth, and describe the growth with the same words. Memory has a fixed base cost, so subtract the value at the smallest size run before fitting only if tests show it is needed. Record the choice in `DECISIONS.md`.
- Label it "Peak extra memory allocated by your code". It excludes the input and will not match LeetCode's number.

## 8. The report

Panel on the problem page, in light and dark themes. It opens after Accepted with the graph showing. The user can collapse it to the headline, and it stays that way next time.

### The graph

The first thing the user sees is one horizontal line with a dot for each solution, from fastest to slowest. Example, with made-up numbers:

```
2.1x slower than the fastest, 27x faster than brute force

Fastest     You          Sorting                     Brute force
  o----------@--------------o-----------------------------o
0.7 ms     1.5 ms         4 ms                          41 ms
O(n)       close to       O(n log n)                    O(n^2)
           linear

Memory: 0.6 MB, close to linear. Hash map: 0.6 MB, O(n)
Two Sum, 1,000 numbers, 15 rounds, measured in your browser
```

Rules:

- Draw it as SVG with no chart library.
- Use a log scale. Print the time under each dot and the ratios as text, because most people will not notice the scale.
- Use one input size for the whole graph: the largest that every solution completed. State it. If a solution was too slow for bigger inputs, say so in one line.
- The ends are our solutions, not LeetCode users. Say "compared with reference solutions" and name each dot.
- If the user's code is clearly faster than every reference, it becomes the left end, labeled "You, fastest here".
- If the verdict against a neighbor is "No clear difference", draw the two dots touching and say "about the same".
- Labels must not overlap. Move them above and below the line when dots are close.
- Selecting a reference dot opens its code next to the user's code, with a one-sentence reason for the difference, taken from the pack.
- Memory is one row under the graph. No second graph in version 1.

### Other panel rules

- States: loading Python, running (with progress and Cancel), result, no pack, unsupported language, mismatch, timed out, error.
- Actions: Run again, Copy result, Turn off automatic runs.
- The details view has the full table: every size, median, interval, exponent, and memory.
- Include this note: "Browser Python is slower than normal Python, so compare the ratios."
- Work with a keyboard and a screen reader. Never use color alone to show faster or slower.

## 9. Security

- The user's code is untrusted. It runs only in the worker, never in the LeetCode page.
- Extension page policy: `script-src 'self' 'wasm-unsafe-eval'; connect-src 'self'; object-src 'self'`. This blocks outside network calls.
- **VERIFY** that Pyodide starts under this policy inside an extension worker. If it needs `unsafe-eval`, use a page listed under `sandbox` in the manifest, with its own policy that allows `unsafe-eval` and still blocks network access. Timers may be coarser there, which the 20 ms rule covers.
- Remove the `js` and `pyodide_js` modules before running any solution, so Python cannot reach browser APIs.
- Use `textContent` for anything that came from code or errors. Never `innerHTML`.
- Store only settings. Do not save submitted code.

## 10. Phases

### Phase 0: prove the risky parts

Build throwaway code for these four questions.

1. Can Pyodide load from the package, in a worker, in an offscreen document, under the policy in section 9?
2. Can the hook read an Accepted submission on the local fake page without breaking the page's own code, including when the hook throws?
3. Is `crossOriginIsolated` true in the worker, and what timer step do we get?
4. How long does the first Pyodide load take, and the second?

Write the steps for a real submission in `MORNING.md`. I will do it by hand.

Test extensions with Playwright's own Chromium and a persistent context. **VERIFY** that extensions load in headless mode. If not, use a visible window.

**Gate**
- [ ] All four answers are written in `DECISIONS.md` with evidence
- [ ] Every VERIFY item in this phase is resolved, or has its fallback in place

### Phase 1: benchmark engine, no extension

Build `harness.py`, `stats.ts`, and the Two Sum, Maximum Subarray, and 3Sum packs. The harness runs in CPython for tests and in Pyodide for real use.

**Gate**
- [ ] Same code against itself, 20 runs in Pyodide: "No clear difference" in at least 19
- [ ] A solution with 20% extra work added is called Slower in at least 18 of 20 runs
- [ ] Brute force on Two Sum has a growth exponent between 1.8 and 2.2, and the standard solution between 0.8 and 1.2
- [ ] On Two Sum, memory growth is "close to linear" for the hash map and "close to constant" for brute force
- [ ] A solution using `x in list` inside a loop is reported as "close to quadratic"
- [ ] A solution that changes its input gets the same answers and a fair time
- [ ] An infinite loop is stopped, and the next benchmark still works

If the first two fail, follow "When something fails". Do not hide it.

### Phase 2: working extension

Connect the hook, service worker, offscreen document, and panel, using the three packs.

**Gate**
- [ ] A fake LeetCode page in Playwright, using saved fixtures, goes from Accepted to report
- [ ] Wrong Answer, Run, and non-Python submissions never start a benchmark
- [ ] Moving between problems without a reload uses the correct slug
- [ ] The graph is correct in four cases: user in the middle, user fastest, user slowest, and two dots about the same
- [ ] The extension sends zero requests of its own to leetcode.com
- [ ] A real LeetCode submission shows a report (WAITING FOR ME)

### Phase 3: all 10 problems

Write the other seven packs and the validator from section 12. Finish every panel state.

**Gate**
- [ ] All 10 packs pass the validator
- [ ] On this Mac, the report appears within 30 seconds of Accepted on the fake page, once Python is loaded
- [ ] Self-comparison passes on all 10 problems
- [ ] README explains the method, its limits, and how to install

### Phase 4: 150 problems

Target list: LeetCode's Top Interview 150, written from what you know, saved as `packs/LIST.md`. Do not fetch the list. I will check it. Leave out any problem you believe needs Premium.

Before adding packs in bulk, build and test support for these input types, with one problem each:

1. Linked list
2. Binary tree
3. Graph and grid
4. Design-a-class

Then add packs in groups of 10 with the pipeline, and commit after each group. Start with arrays, strings, hash maps, two pointers, and sliding windows, then linked lists, trees, graphs, and dynamic programming. From each group, reread two packs in full and compare them with the real rules of the problem.

**Gate**
- [ ] Self-comparison passes on one problem of each new type
- [ ] At least 135 of the 150 packs pass the validator. If fewer pass, mark FAIL and give the real count. Never lower the validator's rules to raise the count
- [ ] Self-comparison in Pyodide passes on 10 packs picked at random with a fixed seed
- [ ] Skipped problems are listed with a reason
- [ ] The extension loads only the pack it needs

### Phase 5: Chrome Web Store drafts, Python only

Write these in `store/`: privacy policy, store description, a reason for each permission, and three screenshots taken from the fake page. Add `npm run package`, which builds the zip. State in the description that the extension is not made or approved by LeetCode. I create the account and submit it.

**Gate**
- [ ] The zip loads in a fresh Chromium profile and produces a report on the fake page
- [ ] The zip contains no test files, source maps, or secrets
- [ ] The Chrome Web Store submission (WAITING FOR ME)

### Phase 6: C++ and Java (not tonight)

Do a throwaway test for each language before any real work. Answer these:

1. Can it compile and run user code inside the browser under the policy in section 9? For C++, test a Clang build for WebAssembly. For Java, test a JVM that runs in the browser.
2. How large is the download, and how long does one compile take?
3. Does the license allow us to ship it?
4. Does self-comparison pass at least 19 of 20 runs? For Java, warm up until times settle, because the JVM speeds up code while it runs.
5. How do we measure memory?

If a language fails in the browser, stop and give me the options: a local helper program, a server, or dropping it. Do not pick one alone.

If it passes, add a runner for that language and reference solutions for the 150 problems. Compare Java only with Java, and C++ only with C++.

**Gate, per language**
- [ ] All five answers are in `DECISIONS.md` with evidence
- [ ] The Phase 1 gate passes in that language
- [ ] The validator checks every solution in every language against the same outputs

### Phase 7: all free problems (not tonight)

Start this only after Phase 6 is decided, so packs do not need to be redone. Continue in groups, most popular first. Problems that fail the validator go on the skipped list.

**Gate**
- [ ] Every free problem has a passing pack or a written reason for skipping it
- [ ] Package size and load time are still acceptable. Agree on limits with me first

## 11. Later: comparing with real users

Do not build this yet. It needs a server and enough users.

The idea: users opt in and send the slug, their ratio to the baseline, the extension version, and nothing else. No code and no username. Show "faster than X% of participants" only after a problem has at least 100 results. Ratios can still differ between computers, so test that before trusting it.

## 12. Pack validator

`uv run pipeline/validate.py <slug>` must check the following. It runs in normal CPython, one pack at a time, so it stays quick:

1. `pack.json` matches the schema and all files exist.
2. The generator gives the same output for the same seed and stays in its declared limits.
3. All solutions agree on every edge case and on 2,000 random small inputs.
4. At least one solution is a simple brute force, written separately from the others. It is what catches a shared mistake.
5. Measured growth roughly matches the declared `time` and `space`. An exponent more than 0.3 away fails. For labels with a log, compare with the exponent the label predicts at the sizes used.
6. Self-comparison of the baseline gives "No clear difference".
7. No file contains LeetCode's problem text.

For new packs, Claude Code writes the generator and solutions from the rules of the problem in its own words, then runs the validator. A pack that fails after three fixes goes in `packs/SKIPPED.md` with the reason. This is the limit for packs, instead of five attempts.

Limit to know about: if every solution misreads the problem the same way, they all agree and still pass. The user's Accepted code is the final check, so a mismatch in the extension should be easy to report.

## 13. Risks

| Risk | Response |
|---|---|
| LeetCode changes its requests | One adapter file, fixtures, and a clear "could not read submission" state |
| Laptop noise gives wrong verdicts | Random order, repeats, intervals, and the Phase 1 gates |
| Browser Python favors different code than normal Python | Say so in the report. In Phase 3, compare rankings in Pyodide and CPython for all 10 problems and record any that flip |
| LeetCode objects to the extension | No scraping, no copied content, no extra requests. This lowers the risk but does not remove it |
| First Python load is slow | Start loading when the user clicks Submit, not after Accepted |

## 14. Defaults for my open decisions

Use these tonight. I may change them later.

- Name: BigOh Meter, kept in one constant so it is easy to change. Store title: "BigOh Meter: real speed and memory for LeetCode"
- License: do not add one. List it in `MORNING.md` as my decision
- Automatic runs: on, with an off switch in the panel
