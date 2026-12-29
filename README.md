<div align="center">

<img src="docs/images/cloud-happy.png" width="140" alt="">

# BigOh Meter

**How fast is your LeetCode solution, really?**

![Python 3](https://img.shields.io/badge/Python-3-5cb3ff)
![Chrome 116+](https://img.shields.io/badge/Chrome-116%2B-5cb3ff)
![538 problems](https://img.shields.io/badge/problems-538-7ee2a0)
![No server](https://img.shields.io/badge/server-none-7ee2a0)

<img src="docs/images/demo.gif" width="560" alt="Two submissions for Maximum Subarray. The O(n²) one gets a raining cloud and the words: There's a faster way. The O(n) one gets a happy cloud and the words: Yay! That's fast.">

Maximum Subarray, first in O(n²), then in O(n). Recorded on a local test page, played at 1.6x speed.

</div>

Submit the same LeetCode code twice and the runtime percentile changes. BigOh Meter is a Chrome extension that runs your Python next to a fast and a slow solution, in your own browser, on the same inputs, many times in random order. So the comparison means something.

- 538 free problems: the Top Interview 150 and 388 other popular ones
- Python 3 only
- No server, no account, no analytics. Your code stays in your browser

BigOh Meter is an independent project. It is not made or approved by LeetCode.

## What you get

| See our solution next to yours | See how time and memory grow |
|---|---|
| <img src="store/screenshot-3.png" alt="Your code and Kadane's algorithm side by side, under the verdict."> | <img src="store/screenshot-4.png" alt="The full report: a graph and a table for time, and the same for memory."> |

## Install

It is not in the Chrome Web Store yet, so you build it yourself. You need [Node](https://nodejs.org) 24 or newer and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/bekzat-uraimov/BigOh_Meter.git
cd BigOh_Meter
npm run setup
npm run build
```

```
built dist with 538 packs
```

Open `chrome://extensions`, turn on Developer mode, click "Load unpacked", and pick `extension/dist`. Reload any LeetCode tab that was already open.

## Use

Submit Python 3 code on a problem. The panel opens and starts measuring while LeetCode is still judging. A speed result only shows once LeetCode says Accepted.

The line has a dot for each solution, fastest on the left, and the small cloud is your code. The buttons open the memory line, the code side by side, and the full report. The switch for automatic runs is at the end of the full report.

| | Color | Meaning |
|:-:|---|---|
| <img src="docs/images/cloud-happy.png" width="72" alt="Happy cloud"> | Green | You are nearer to our best solution than to the slow one |
| <img src="docs/images/cloud-think.png" width="72" alt="Thinking cloud"> | Amber | A decent answer past the halfway point, or fast now but slowing down faster on big inputs |
| <img src="docs/images/cloud-worried.png" width="72" alt="Worried cloud, raining"> | Red | About as slow as the slow solution |

You can also poke the cloud.

## How it measures

```mermaid
flowchart LR
  A[You press Submit] --> B[Same answers as<br>our best solution?]
  B -- yes --> C[Up to 15 rounds,<br>random order]
  B -- no --> X[No timing]
  C --> D{LeetCode says<br>Accepted?}
  D -- yes --> E[Verdict]
  D -- no --> Y[No speed result]
```

1. Your code must first give the same answers as our best solution on small inputs. If it does not, there is no timing.
2. Each sample repeats the call until it takes at least 20 ms, so the browser's coarse clock does not matter.
3. Samples run in up to 15 rounds. Each round has one sample per solution in a new random order, so a slow moment on your computer hits everyone.
4. The result is the median of the per-round ratios, with a 95% bootstrap interval. If the interval includes 1, or the gap is under 5%, the two count as the same.
5. Growth comes from a line fitted through the largest three sizes on a log scale.
6. Memory is the peak extra memory, measured in a separate run with `tracemalloc`.

Python runs in the browser through [Pyodide](https://pyodide.org). Its license and Python's are in `extension/licenses/`.

## Limits

- Python in the browser is slower than normal Python. Compare ratios, not milliseconds.
- Measuring cannot tell O(n) from O(n log n), so your own growth always says "about".
- 78 problems have inputs too small or irregular to show growth. The report says so.
- Memory leaves out the input and the call stack. It will not match LeetCode's number.
- The input limits in the packs were written from memory and not checked against the live site. If you see "Our answer differs from yours", use "Copy details" and open an issue.
- Most Common Word and Climbing Stairs do not grow as their labels predict in our own check. Their answers and comparisons are fine.
- Recursion through `@cache` deeper than a few hundred calls overflows the browser's stack. Every solution then runs again with a slower cache, and the report tells you.
- A cache kept at module level survives between calls inside one sample, which makes that code look faster than it is.
- `numpy` and `sortedcontainers` are not included.

## If something goes wrong

**Nothing opens.** Reload the problem page. The extension starts when a problem page fully loads, so clicking over from another LeetCode page may not be enough.

**"Could not read this submission".** LeetCode may have changed its requests. On `chrome://extensions`, click "service worker" under BigOh Meter and run `chrome.storage.local.set({debug: true})`. Submit again, then open an issue with the `[BigOh Meter]` lines from the LeetCode tab's console. They have field names only, not your code.

## Develop

```sh
npm run check          # types, lint, unit tests, Python tests, pack correctness, build
npm run e2e            # the built extension in Chromium against a local fake page
npm run gate -- 1      # timing gates, slow, use an idle computer
npm run package        # the zip for the Chrome Web Store
npm run demo           # records the GIF above, needs ffmpeg
```

| Folder | What is in it |
|---|---|
| `extension/` | The extension, its Python harness, and its tests |
| `packs/` | One folder per problem, generated. `packs/LIST.md` lists them |
| `pipeline/` | Builds the packs and checks them |
| `evidence/` | Saved output of the timing gates |

`DECISIONS.md` has the reasons behind the design, and `PLAN.md` is the original plan.
