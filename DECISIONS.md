# Decisions

What was decided, what else was considered, and why.

## Scope

**All 150 problems at once, from the provided data.** The plan started with 10. The data already has two tested solutions and an input maker for each of the 150, so doing 10 first would have meant doing the same work twice. Problems 217 and 347 from the first ten are not in the Top 150, so they have no pack.

**Two reference solutions, not three.** The data has a fast and a slow one. A tuned third version would mostly show Python tricks.

**The zip is not in git.** Its test cases include examples that look like LeetCode's own. Packs keep only tiny cases (24 characters or less) and make the rest with their own generators. The packs in git are complete without the zip.

## Phase 0: the risky parts

Evidence: `evidence/phase-0/`.

**Can Pyodide load in a worker, in an offscreen document, under the strict policy? Yes.** It needs `wasm-unsafe-eval` but not `unsafe-eval`, so the sandbox fallback was not needed. A request to another site from the worker was blocked.

**Can the hook read a submission without breaking the page? Yes, on the fake page.** Unit tests cover the page reading its own response, a `Request` object body, a network error, and our own code throwing. The fixture is a real capture. The full extension on the real site has not been tried.

**Is the worker cross-origin isolated? Yes.** The timer step is 5 microseconds. Samples still last at least 20 ms, so the method does not depend on it.

**How long does Python take to load?** 0.85 s the first time and 0.78 s the second. Loading starts at Submit, so most of it overlaps with LeetCode's judging.

**Do extensions load in headless Chromium? Yes**, with Playwright's `chromium` channel.

**Found on the way: `@cache` recursion crashes browser Python.** Plain recursion works to 100,000 calls, but recursion through the built-in `lru_cache` overflowed the browser's stack somewhere between 300 and 600 calls and killed the interpreter. This is a common LeetCode pattern. Options were to refuse such code, to always use a slower cache, or to switch only when needed. We switch only when needed: after a crash, everything restarts with a cache written in Python, for the reference solutions too, and the report says so.

## Phase 1: the engine

**TypeScript drives, Python measures.** Each sample is one message to the worker. A stuck call can then be stopped by ending the worker, and nothing else is lost.

**Inputs are copied only when a solution changes them.** The plan said to copy for every call. For binary search on 100,000 numbers that would mean gigabytes of copies per sample. The harness compares the input before and after one call. If any solution changes it, every solution at that size gets fresh copies, so nobody has an advantage.

**Sizes are tried from small to large.** The plan measured the graph size first. Going upward means a solution times out at most once, because larger sizes are skipped after that. The graph still gets its rounds first.

**The overhead of one call is included.** Creating `Solution()` and calling the method costs a fraction of a microsecond for every solution. It pulls ratios of very fast code toward 1. Subtracting it would add noise.

**Memory growth uses the plain values in the report.** The Phase 1 gate passes without subtracting a base cost.

**Linked nodes are cut apart before Python frees them.** Python frees a chain of nodes by recursion. In the browser, a chain of about 1,000 nodes overflowed the stack and killed the interpreter, even for solutions without any recursion. The harness now keeps results until the timer stops, then removes every link. This also keeps the cost of freeing results out of the time. Rebuilding nodes is slow, so a sample rebuilds at most 250,000 of them, which can make it shorter than 20 ms.

## Phase 2: the extension

**Wait for the offscreen document, and never hide a lost message.** Chrome says the document exists while it is still loading. A run sent in that moment disappeared, and the panel stayed on "Loading Python". The end-to-end tests found it.

**Panel attached to `<html>` in a shadow root.** LeetCode redraws its own part of the page after a submission and changes the address. The panel is outside that part. Page styles do not reach into it. The root is open, so tests can look inside. It only shows the user their own code and our references, so there is nothing to hide from the page.

**One job at a time.** A new run from the same tab replaces the old one. A run from another tab waits, because two at once would spoil both.

**Python cannot reach the browser.** `js`, `pyodide_js`, and Pyodide's own modules are blocked before user code runs. This is a second layer. The real protection is the page policy, which blocks the network, and the worker, which has no access to the LeetCode page.

**TypeScript 6.0.3, not 7.** The lint tool does not support version 7 yet.

## Phases 3 and 4: packs

**The importer builds packs from three files:** `table.txt` (types, labels, limits), `overrides.py` (corrections), and `solutions/` (rewritten solutions). Fixing a rule fixes all packs at once.

**Grids count cells, not sides.** Then O(m * n) reads as "close to linear", which is what people expect.

**The validator found real mistakes in the first version.** 103 of 150 passed the first timing run. The other 47 had one of these causes:

- Wrong label. The Kadane solution was labeled O(1) memory, but `nums[1:]` copies the list, so it is O(n).
- An input that did not reach the worst case. Word Ladder ended early, and Sqrt(x) ignored the size.
- A "quadratic" solution whose slow part is a fast copy inside Python. At LeetCode's limits it measured as linear. Eleven slow solutions were rewritten so their label is true at sizes people can test.
- Memory steps. Python allocates numbers above 256 and grows sets in jumps, so some sizes moved.

**A label can carry an exact cost.** O(4^n / sqrt(n)) is only right for large n. At n = 8 the exact count is the Catalan number, so the validator compares with that. The 0.3 limit was not changed.

**Memory check: plain fit first, then without the fixed cost.** Each call allocates about 1 KB no matter what. For lists of 100 numbers that hides the growth. If the plain fit does not match the label, the validator subtracts the smallest size from both the measurement and the label's cost, and compares again. For constant labels, a change under 1 KB counts as constant. This gives small packs a second chance, so it is a little more forgiving than one fit. The plan allows the subtraction if tests show the need, and they did.

**15 packs have no growth check.** Their inputs are too small or irregular, such as a 9 by 9 board or a list of at most 30 nodes. They have a reason in `pack.json`, the panel shows it, and `packs/LIST.md` lists them. They pass every other check.

**Memory labels say "call stack" when that is where the memory goes.** `tracemalloc` does not see Python's stack, so the measured number leaves it out.

**Every pack ran once in real Chromium.** The validator uses normal Python, so it cannot see browser problems. All 150 gave a report, ranked fast before slow as in normal Python, and said "same" for their own fast solution. The slowest took 24.3 s. Before the fix for linked nodes, Sort List failed this check. Evidence: `evidence/phase-4/all.txt`.

**Built-in functions can rank differently in the browser.** A Maximum Subarray version made of `max`, `map`, and `accumulate` was 3.7x slower than a plain loop in the browser. Calls from C into Python functions cost more there. The report says to compare ratios, but a solution built on such calls can look worse than it is.

## Phase 5: store drafts

**Only pages under `/problems/` load the extension.** The plan allows nothing else. The cost: clicking to a problem from another LeetCode page, without a full page load, leaves the extension out until a reload. Matching all of `https://leetcode.com/*` would fix it, but asks for more access. That is an open choice.

**The name is in one file**, `extension/src/config.ts`. The build copies it to the manifest.

## After the first version: start at Submit, simpler panel (2026-12-28)

**Measuring starts at Submit, not after Accepted.** The code is already in the submit request, so waiting only wasted time. This changes the plan's rule that a Wrong Answer never starts a benchmark. The rule is now that rejected code never shows a speed result: `session.ts` holds the result until the verdict and stops the run on a rejection.

**An exception shows at once, a different answer waits.** An exception explains itself. A different answer could be the user's bug or a mistake in our pack, and only LeetCode's verdict tells which.

**Every run has a number.** Results can now arrive before the verdict, so a late message from an old run could land on new code. The panel ignores any message with another number.

**A first result after 7 rounds.** Seven is the minimum the graph already had. It uses the same comparison and is marked "Still measuring". Nothing about the final measurement changed.

**Bars instead of dots on a line.** This replaces the graph in PLAN.md section 8. The scale is linear, so twice as long is twice as slow. It fits the user and the best solution, and a much slower reference fades out at the edge. Otherwise someone 9.5x slower than the best saw two bars of the same length. The dots needed a log scale, which most people do not notice.

**Three colors: green, amber, red.** Green is as fast as the best reference or faster. Red is 2x slower or more. Amber sits between, and also covers code that is fast at this size but slows down faster. Without it, 1.1x slower would look like a failure. Color is never alone: the title and the face say the same.

**Animation only on the final result.** Confetti during the measurement could disturb the timing. It is off for people who ask their system for less motion.

## 538 problems (2026-12-28)

**A second, shorter table.** `table_popular.txt` takes labels from the source data, and `labels.py` turns them into costs. Wrong labels are corrected in `overrides_popular.py`, with the reason.

**20 slow solutions rewritten,** for the same reason as the first 11: their slow part was a fast copy inside Python, so they did not measure as quadratic.

**Some costs keep a fixed part,** such as `n + 1000` for a loop over 1,000 values, or 56 bytes for every short list. The 0.3 limit did not change.

**Slow solutions that run on fewer than 20 items have a constant memory cost in some packs.** Fixed costs hide the growth there. This makes the memory check weaker for those solutions.

**The validator changed in three ways.** A check stops after 30 s, the official title may contain phrases such as "Given a", and code runs once before its memory is measured, as in the extension.

**`isBadVersion` and `guess` are provided** as on LeetCode. The hidden value never reaches the solution.

## The cloud window (2026-12-28)

**Graphs of time and memory replace the bars.** Lines go through the measured sizes, and between two sizes they assume steady growth. The scale fits the user and the best solution, so a much slower one leaves through the top. Problems with one input size, and the first result, still show bars.

**Memory is measured at every size,** so both graphs cover the same range. The small sizes add little time.

**The cloud is a set of ready-made images,** made by `extension/art/render.ts` from a 3D model. Drawing 3D live would compete with the code being timed. The one shown during measuring has 10 frames per second. People who ask for less motion get still images.

**The images are web accessible on leetcode.com.** A page can only show an extension's image that way. It adds no permission, but LeetCode could use it to notice that the extension is installed.

**"You" is now "Your code",** and the full report has one row per input size and one column per solution.

**Later the same day: sliders and a terminal look replace the Mac-style window.** The window looked like part of LeetCode, and its round buttons were an obvious copy. The panel is now always dark, in one fixed-width font, with the words "hide" and "close". The main view has one line for time and one for memory, with a dot per solution, as in PLAN.md section 8. The graphs moved to the full report. The dots use a log scale, because one very slow solution would push the others to the same spot. The values are printed and the report says so. The cloud lost its arms and legs, and it rains when the code is slow.

**The panel says each thing once.** The title compares the time, so the time line only says how it grows. The ratio between two dots is printed on the line, which also explains the log scale. The user's stop is a small cloud, so it stands out by shape and not only by color. A slow result has one clear next step, a button that opens the best solution's code. "hide" leaves a small chip with the cloud and the verdict.

**Red is for code near the slow solution.** Some best solutions are rare tricks, such as Manacher. A normal good answer was 16x slower than that and 13x faster than the slow one, and showed as red. At least 5x faster than the slow solution is now amber. The title still gives the full number.

## Friendlier verdicts and a live cloud (2026-12-28)

**Halfway decides green.** Code 1.2x slower than our best showed amber, which discouraged a very good answer. The user asked for green when code is nearer to our best than to the slow solution. Halfway is on the log scale of the line, so it matches what the dots show. The exact gap stays visible as a small note.

**The main view has one line.** Memory, code, and the report open from three buttons, one at a time.

**The cloud is live 3D only under the pointer,** and never while code is being timed. Then it uses WebGL to look at the pointer and dent where it is pressed. The rest of the time it is a ready-made animation. Without WebGL it is only squeezed. For people who ask for less motion it stays still.

## Before publishing (2026-12-28)

**No copied example inputs.** The source data had example inputs, and some came from LeetCode. 1,499 of them were in 491 packs. Every small input now comes from our own generators, 40 per problem instead of 25, and from a short list written for branches those miss. For every solution, the new inputs reach every line the old ones did. The sudoku is our own too. Some tiny inputs still equal an example by chance.

**Version 1.0.0** is the first version meant for the Chrome Web Store.

**Nothing keeps running after a result (1.0.1).** The cloud and the cursor moved forever, over a blurred background. That took 18% of a processor core for as long as the result was open, and 22% when hidden. The cloud now plays twice and holds still, the cursor stops, and the blur is gone: about 1%. The hidden document that runs Python closes after 20 idle seconds, which gives back about 200 MB.
