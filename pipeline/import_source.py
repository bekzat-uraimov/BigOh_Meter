"""Build packs/ from the problem zip, table.txt and table_popular.txt.

Usage: uv run pipeline/import_source.py <zip> [slug ...]

The zip also has example inputs, some of them from LeetCode. They never go into a pack. Every
input comes from a generator or from EDGE in overrides.py.
"""
import json
import math
import re
import shutil
import sys
import zipfile
from pathlib import Path

import labels
import overrides as ov
import overrides_popular as popular

ROOT = Path(__file__).resolve().parent.parent
PACKS = ROOT / "packs"
SLOW_MS, FAST_MS = 20, 40
SMALL_CASES = 40
COST_NAMES = {name: getattr(math, name) for name in ("log2", "comb", "factorial", "isqrt")} | {"min": min, "max": max}
PLAIN_COST = {
    "O(1)": "1", "O(log n)": "log2(n)", "O(n)": "n", "O(n log n)": "n*log2(n)", "O(n^2)": "n**2",
    "O(n^3)": "n**3", "O(h)": "log2(n)", "O(n * h)": "n*log2(n)",
}


def parse_label(text):
    label, _, cost = text.strip().partition("=")
    return label, cost or PLAIN_COST.get(label)


def parse_solution(text, which, number):
    name, time, space = text.split("; ")
    (time, time_cost), (space, space_cost) = parse_label(time), parse_label(space)
    return {"label": name, "time": time, "space": space,
            "cost": {"time": ov.COST.get((number, which), time_cost), "space": space_cost}}


def expand_row(p, row):
    """Give a row of table_popular.txt the shape of a row of table.txt."""
    number, types, returns, compare, unit, fast, slow, limits = row
    returns, _, result = returns.partition(">")
    size = "O(m * n)" if unit == "cells" else "O(n)"
    output = None if returns in ("int", "bool", "float", "void", "ListNodeRef", "TreeNodeRef") else size
    if returns in ("ListNode", "TreeNode", "NextTreeNode", "MultiNode") and types.startswith(returns):
        output = None  # The nodes are reused.
    fields = []
    for which, name, source in (("fast", fast, p["optimal"]), ("slow", slow, p["slower"])):
        chosen = popular.LABEL.get((int(number), which), (None, None))
        parts = [name]
        for key, override in zip(("time", "space"), chosen):
            if override == "call stack":
                override = "O(n) call stack=1"
            if override:
                label, cost = parse_label(override)
                cost = cost or labels.cost(label, unit)
            else:
                label, cost = labels.read(source[key], unit, output if key == "space" else None)
            if p["id"] in ov.FIXED:
                cost = "1"
            assert cost, f"{number} {which}: no cost model for {label!r}"
            parts.append(f"{label}={cost}")
        fields.append("; ".join(parts))
    return [number, types, returns, result or "return", compare, unit, *fields, limits]


def parse_limits(text):
    limits = {}
    for part in text.split("; "):
        name, *ranges = part.split()
        limits[name] = [[float(x) if "e" in x else int(x) for x in r.split("..")] for r in ranges]
    return limits


def cost_at(expr, n):
    return eval(expr, {"__builtins__": {}}, {**COST_NAMES, "n": n})


def nice(x):
    digits = 10 ** max(0, int(math.log10(x)) - 1)
    return int(x // digits * digits)


def reach(cost, n, ms, target):
    """Largest size up to n whose predicted time stays under target ms."""
    size = n
    while size > 20 and ms * cost_at(cost, size) / cost_at(cost, n) > target:
        size *= 0.95
    return size if size == n else nice(size)


def by_side(p, unit):
    return unit == "cells" and p["id"] not in ov.FIXED and p["id"] in POPULAR


def pick_sizes(p, fast, slow, unit):
    number, large = p["id"], p["large"]
    if number in ov.FIXED:
        size = ov.FIXED[number][0]
        return [size], size
    if number in ov.SIZES:
        return ov.SIZES[number]
    if number in (73, 130, 200, 221) or by_side(p, unit):  # the source counts sides, packs count cells
        large = {"n": large["n"] ** 2, "timingN": large["timingN"] ** 2}
    top_slow = reach(slow["cost"]["time"], large["timingN"], p["ms"]["slower"], SLOW_MS)
    top_fast = reach(fast["cost"]["time"], large["n"], p["ms"]["optimalLarge"], FAST_MS)
    sizes = [nice(top_slow / 4), nice(top_slow / 2), top_slow]
    if top_fast >= top_slow * 6:
        sizes += [nice(math.sqrt(top_slow * top_fast)), top_fast]
    elif top_fast >= top_slow * 1.5:
        sizes.append(top_fast)
    return sizes, top_slow


def split_helpers(text):
    return {re.match(r"def (\w+)", block)[1]: re.sub(r" +#.*", "", block.rstrip(), count=1)
            for block in re.split(r"\n(?=def )", text)[1:]}


def used_helpers(code, helpers):
    names = {name for name in helpers if re.search(rf"\b{name}\(", code)}
    while True:
        more = {h for name in names for h in helpers if re.search(rf"\b{h}\(", helpers[name])}
        if more <= names:
            return [helpers[name] for name in helpers if name in names]
        names |= more


def empty_input(params, limits):
    """The empty list, text, or tree, for problems with one input that may be empty."""
    if len(params) != 1 or params[0]["name"] not in limits or limits[params[0]["name"]][0][0] != 0:
        return []
    kind = params[0]["type"]
    if kind == "CyclicListNode":
        return [[[[], -1]]]
    return [[""]] if kind == "string" else [[[]]] if kind.endswith("[]") or "Node" in kind else []


def generator_source(p, compare, helpers, small_max, unit, params, limits):
    number = p["id"]
    make = ov.MAKE.get(number, p["large"]["code"])
    if number in ov.THRESHOLD:
        make = make.replace(*ov.THRESHOLD[number])
    sides = by_side(p, unit) and number not in ov.MAKE
    if sides:
        make = make.replace("def make(", "def make_side(").replace("n < 20", "n < 6").replace("n > 20", "n > 6")
    cyclic = number in (141, 142)
    wrap = "[[args]]" if cyclic else "[args]"
    # balanced_bst needs at least one node.
    own = ov.EDGE.get(number, []) + ([] if compare == "custom:balanced_bst" else empty_input(params, limits))
    blocks = used_helpers(make, helpers)
    if number in ov.EXTRA_HELPERS:
        blocks.append(ov.EXTRA_HELPERS[number])
    small = ov.SMALL.get(number, f"make{'_side' if sides else ''}(R.randint(1, {small_max}), R)")
    if number in ov.SMALL:
        blocks = used_helpers(make + small, helpers)
    if compare in ("custom:bst_with", "custom:bst_without"):
        blocks.append(helpers["walk"])
    if sides:
        make += "\n\n\ndef make(n, R):\n    return make_side(math.isqrt(n), R)"
    blocks += [make, f"""def cases(size, seed):
    args = make(size, random.Random(seed))
    return {wrap}""", f"""def small(seed):
    R = random.Random(seed)
    args = {small}
    return {'[args]' if cyclic else 'args'}""", f"""def edge_cases():
    return {f"{own!r} + " if own else ""}[small(seed) for seed in range({SMALL_CASES})]"""]
    if compare.startswith("custom:"):
        blocks.append(ov.CUSTOM[compare[7:]])
    body = "\n\n\n".join(blocks)
    modules = [m for m in ("itertools", "math", "random", "string") if re.search(rf"\b{m}\.", body)]
    head = "".join(f"import {m}\n" for m in modules)
    if "Counter(" in body:
        head += "from collections import Counter\n"
    return f"{head}\n\n{body}\n"


def build(p, row, helpers):
    if len(row) == 8:
        row = expand_row(p, row)
    number, types, returns, result, compare, unit, fast, slow, limits = row
    number = int(number)
    slug = p["url"].rstrip("/").split("/")[-1]
    code = p["optimal"]["code"]
    design = "class Solution" not in code
    if design:
        method = re.search(r"^class (\w+)", code, re.M)[1]
        names = (re.search(r"def __init__\(self,? ?(.*?)\)", code) or [0, ""])[1]
    else:
        method, names = re.findall(r"^    def (\w+)\(self,? ?(.*?)\)", code, re.M)[-1]
    names = {160: "heads", 278: "n, bad", 374: "n, pick", 297: "root"}.get(number, names)
    names = [x.strip() for x in names.split(",") if x.strip()]
    types = [t for t in types.split(",") if t]
    assert len(names) == len(types), (slug, names, types)
    fast, slow = parse_solution(fast, "fast", number), parse_solution(slow, "slow", number)
    sizes, slow_max = pick_sizes(p, fast, slow, unit)

    folder = PACKS / slug
    shutil.rmtree(folder, ignore_errors=True)
    (folder / "solutions/python").mkdir(parents=True)
    solutions = []
    for sol_id, info, source in (("fast", fast, p["optimal"]), ("slow", slow, p["slower"])):
        override = ROOT / f"pipeline/solutions/{slug}/{sol_id}.py"
        text = override.read_text() if override.exists() else source["code"] + "\n"
        (folder / f"solutions/python/{sol_id}.py").write_text(text)
        solutions.append({"id": sol_id, "label": info["label"],
                          "files": {"python": f"solutions/python/{sol_id}.py"},
                          "time": info["time"], "space": info["space"], "cost": info["cost"]})
    if slow_max < sizes[-1]:
        solutions[1]["maxSize"] = slow_max
    pack = {
        "schema": 1, "checked": False, "slug": slug, "number": number, "title": p["title"],
        "method": method, "kind": {297: "codec", 341: "iterator"}.get(number, "design" if design else "function"),
        "params": [{"name": n, "type": t} for n, t in zip(names, types)],
        "returns": returns, "result": result, "compare": compare,
        "unit": unit, "limits": parse_limits(limits), "sizes": sizes,
        "solutions": solutions, "baseline": "fast",
        "why": {"fast": ov.IDEA.get((number, "fast"), p["optimal"]["idea"]), "slow": ov.IDEA.get((number, "slow"), p["slower"]["idea"])},
    }
    if number in ov.FIXED or number in ov.NO_FORMULA:
        pack["noGrowth"] = ov.NO_FORMULA.get(number) or ov.FIXED[number][1]
    (folder / "pack.json").write_text(json.dumps(pack, indent=2) + "\n")
    small_max = ov.SMALL_MAX.get(number, 8)
    (folder / "generator.py").write_text(generator_source(p, compare, helpers, small_max, unit, pack["params"], pack["limits"]))
    return slug


def read_table(name):
    lines = (ROOT / "pipeline" / name).read_text().splitlines()
    return [line.split("|") for line in lines if line and not line.startswith("#")]


POPULAR = {int(row[0]) for row in read_table("table_popular.txt")}


def main():
    archive = zipfile.ZipFile(sys.argv[1])
    problems = {p["id"]: p for p in json.loads(archive.read("problems.json"))}
    helpers = split_helpers(archive.read("helpers.py.txt").decode())
    wanted = set(sys.argv[2:])
    rows = read_table("table.txt") + read_table("table_popular.txt")
    built = [build(problems[int(r[0])], r, helpers) for r in rows
             if not wanted or problems[int(r[0])]["url"].rstrip("/").split("/")[-1] in wanted]
    print(f"built {len(built)} packs")


if __name__ == "__main__":
    main()
