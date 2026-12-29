# BigOh Meter

Read `PROGRESS.md` first, then the section of `PLAN.md` you are working on.

Commands, from the repo root:

- `npm run setup`: install everything
- `npm run check`: types, lint, unit tests, Python tests, pack correctness, build. Runs in parallel
- `npm run e2e`: the built extension in Chromium against the fake page
- `npm run gate -- N`: measurable gate items of phase N. Run nothing else at the same time
- `uv run pipeline/validate.py <slug>`: every check on one pack
- `npm run package`: build the store zip

Rules:

- Never open leetcode.com from a script. Tests answer every request locally.
- Only `extension/src/leetcode-adapter.ts` knows LeetCode's request shapes.
- `packs/` is generated. Change `pipeline/table.txt`, `pipeline/table_popular.txt`, `pipeline/overrides.py`, `pipeline/overrides_popular.py`, or `pipeline/solutions/`, then run `uv run pipeline/import_source.py <zip>`. The zip is not in git.
- Do not loosen a threshold in `validate.py` or in the gates to make something pass.
- Record choices in `DECISIONS.md`.
