# Progress

Phases 0 to 5 are done, apart from two items only the owner can do. Phases 6 and 7 are not started, as planned.

The numbers come from one run of every gate from a clean clone on 2026-12-28, on an Apple M3 Pro. The exceptions are marked. Output is in `evidence/`.

| Phase | Gate item | State | Result |
|---|---|---|---|
| 0 | Four answers in `DECISIONS.md` with evidence | PASS | Pyodide loads, hook works on the fake page, isolated with a 5 us timer, 0.85 s then 0.78 s |
| 0 | VERIFY items resolved | PASS | No fallback was needed |
| 1 | Same code against itself, 19 of 20 | PASS | 20 of 20 |
| 1 | 20% extra work called slower, 18 of 20 | PASS | 20 of 20 |
| 1 | Two Sum time exponents | PASS | Brute force 2.079, hash map 0.995 |
| 1 | Two Sum memory growth | PASS | Close to linear, close to constant |
| 1 | `x in list` is close to quadratic | PASS | n^1.98 |
| 1 | Changed input: same answers, fair time | PASS | 1.07x the time of the version that copies |
| 1 | Endless loop stopped, next run works | PASS | |
| 2 | Accepted to report on the fake page | PASS | |
| 2 | Wrong Answer, Run, other languages never start | PASS | The Wrong Answer and Run fixtures are unconfirmed |
| 2 | Correct slug after moving without a reload | PASS | |
| 2 | Graph in four cases | PASS | |
| 2 | No requests of its own to leetcode.com | PASS | Only the page's own six requests were seen |
| 2 | A real submission shows a report | PASS | Tested by the user on 2026-12-28 with version 0.5.0, Longest Palindromic Substring, Accepted |
| 3 | First 10 packs pass the validator | PASS | 217 and 347 are not in the Top 150. Group Anagrams and Majority Element stand in for them |
| 3 | Report within 30 s | PASS | Slowest of all 150 packs: 24.3 s (separate run) |
| 3 | Self-comparison on 10 problems | PASS | 30 of 30 runs |
| 3 | README | PASS | |
| 4 | Self-comparison, one problem per new type | PASS | 12 of 12 runs |
| 4 | At least 135 of 150 packs pass the validator | PASS | 149. Climbing Stairs failed: time n^0.69, label predicts n^1.00, limit 0.30. 15 of the 149 have no growth check |
| 4 | Self-comparison on 10 random packs | PASS | 10 of 10 |
| 4 | Skipped problems listed | PASS | None skipped |
| 4 | Only the needed pack is loaded | PASS | One file per problem, read by name |
| 5 | Zip gives a report in a new profile | PASS | 6.6 MB |
| 5 | No tests, source maps, or secrets in the zip | PASS | |
| 5 | Chrome Web Store submission | WAITING FOR ME | Drafts in `store/` |

Extra checks, not in the plan: all 150 packs ran once in Chromium and gave a report (separate run), and 1,130 of 1,130 expected outputs from the source data match.

Not done from the plan: rereading two packs from each group of 10 against the real rules. About 45 solutions were read while fixing problems, not on a schedule.

## Start at Submit and simpler panel (2026-12-28)

The table above describes the version before this change. The "Wrong Answer never starts" item is replaced: rejected code now starts, is stopped, and never shows a speed result. The dot graph is replaced by bars. See `DECISIONS.md`.

- `npm run check`: PASS. Browser tests: 18 of 18
- Two Sum on the fake page with 3 s of judging, three runs: first result 3.3 s after Submit, final 7.6 s
- Not rerun: the timing gates and the 150-pack Chromium sweep. The store zip is from before this change
- Real LeetCode: still WAITING FOR ME

## 538 problems (2026-12-28)

The second zip has the first 150 problems unchanged and 388 new ones. The first 150 packs did not change.

- Correctness: 538 of 538. Source outputs: 3,726 of 3,726 match (not counting stored inputs the slow solution cannot finish)
- Timing: 387 of 388 new packs. The first run gave 300. The other 88 were corrected and timed again, some twice
- FAIL: Most Common Word, slow time n^1.69, label predicts n^2.00, limit 0.30. Climbing Stairs also still fails
- Every new pack ran both solutions at every size in Chromium: 388 of 388. No speed was judged there
- Not done: a full report in Chromium for each new pack (well over an hour), so the 30 s limit and ranking are unproven for them
- 78 packs have no growth check, because their inputs are too small or irregular
- Input limits of the new packs are from memory
- Real LeetCode: WAITING FOR ME

## Real LeetCode (2026-12-28)

The user submitted Longest Palindromic Substring on the live site with version 0.5.0 and got a full report. This confirms the submit and check requests, the panel, the cloud images, and Python under the real page. Not yet seen there: Wrong Answer, the Run button, and other languages.
