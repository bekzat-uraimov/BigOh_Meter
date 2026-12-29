"""Check packs against the rules in PLAN.md section 12.

Usage: uv run pipeline/validate.py [--only correctness|timing] [--report FILE] [slug ...]
Correctness, which includes memory growth, runs in parallel. Timing always runs alone,
one pack at a time.
"""
import argparse
import json
import math
import random
import re
import signal
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "extension/python"))
import harness  # noqa: E402

PACKS = ROOT / "packs"
SCHEMA = json.loads((ROOT / "pipeline/pack.schema.json").read_text())
PRELUDE = (ROOT / "extension/python/prelude.py").read_text()
SMALL_INPUTS = 2000
CHUNK = 250
GROWTH_TOLERANCE = 0.3
SELF_BLOCKS = 15
FIXED_BYTES = 1024
JOB_SECONDS = 30  # The slowest honest check takes a few seconds. Longer means an input explodes.
COST_NAMES = {"log2": math.log2, "comb": math.comb, "factorial": math.factorial, "isqrt": math.isqrt, "min": min, "max": max}
SITE_TEXT = re.compile(r"\b(given an?|you are given|return the|example \d|constraints:|follow[- ]up)\b", re.I)


def load(slug):
    folder = PACKS / slug
    pack = json.loads((folder / "pack.json").read_text())
    jsonschema.validate(pack, SCHEMA)
    assert pack["slug"] == slug, "slug does not match the folder"
    ids = [s["id"] for s in pack["solutions"]]
    assert pack["baseline"] in ids and set(pack["why"]) == set(ids), "baseline or why does not match solutions"
    sources = {s["id"]: (folder / s["files"]["python"]).read_text() for s in pack["solutions"]}
    bench = harness.Bench(pack, (folder / "generator.py").read_text(), sources, PRELUDE)
    return pack, bench


def outside(data, ranges):
    """Return a message when data leaves its declared ranges."""
    if data is None or not ranges:
        return None
    lo, hi = ranges[0]
    if isinstance(data, (list, str)):
        size = len(data) - (data.count(None) if isinstance(data, list) else 0)
        if not lo <= size <= hi:
            return f"length {size} is outside {lo}..{hi}"
        if isinstance(data, list):
            return next((m for m in (outside(x, ranges[1:]) for x in data) if m), None)
        return None
    return None if lo <= data <= hi else f"value {data} is outside {lo}..{hi}"


def check_limits(pack, data):
    if pack["kind"] == "design":
        found = {"calls": len(data[0]) - 1}
    else:
        found = {p["name"]: d[0] if p["type"] in ("CyclicListNode", "ListNodeInside") else d for p, d in zip(pack["params"], data)}
    assert set(found) == set(pack["limits"]), f"limits name {set(pack['limits'])}, inputs have {set(found)}"
    for name, value in found.items():
        problem = outside(value, pack["limits"][name])
        assert not problem, f"{name}: {problem}"


def check_inputs(pack, bench, inputs):
    for data in inputs:
        check_limits(pack, data)
        want = bench.output(pack["baseline"], data)
        assert bench.same(data, want, want), f"baseline rejects its own output on {harness.short(data)}"
        for s in pack["solutions"]:
            got = bench.output(s["id"], data)
            assert bench.same(data, got, want), (
                f"{s['id']} gives {harness.short(got)}, baseline gives {harness.short(want)} on {harness.short(data)}")
    return len(inputs)


def check_static(slug):
    pack, bench = load(slug)
    for path in (PACKS / slug).rglob("*"):
        # The official title may contain such words itself.
        if path.is_file() and (hit := SITE_TEXT.search(path.read_text().replace(pack["title"], ""))):
            raise AssertionError(f"{path.name} contains the phrase {hit[0]!r}")
    if "noGrowth" not in pack:
        for s in pack["solutions"]:
            count = sum(n <= s.get("maxSize", math.inf) for n in pack["sizes"])
            assert count >= 3, f"{s['id']} has only {count} sizes"
    gen = bench.generator
    for size in pack["sizes"]:
        inputs = gen["cases"](size, 1)
        assert inputs == gen["cases"](size, 1), f"cases({size}) is not repeatable"
        assert json.loads(json.dumps(inputs)) == inputs, "inputs are not plain JSON"
        for data in inputs:
            check_limits(pack, data)
    return check_inputs(pack, bench, gen["edge_cases"]() + bench.cases(pack["sizes"][0]))


def check_random(slug, first):
    pack, bench = load(slug)
    return check_inputs(pack, bench, [bench.generator["small"](1000 + first + i) for i in range(CHUNK)])


def slope(xs, ys):
    xs, ys = [math.log(x) for x in xs], [math.log(y) for y in ys]
    return statistics.linear_regression(xs, ys).slope


def costs(expr, sizes):
    return [eval(expr, {"__builtins__": {}}, {**COST_NAMES, "n": n}) for n in sizes]


def memory_slopes(expr, sizes, measured):
    """Expected and measured exponents, plain if they agree, else without the fixed cost.

    Every call allocates some fixed memory, such as the solution object and its inner
    functions. On small inputs that hides the growth. Taking the smallest size away
    cancels it, and doing the same to the label's cost keeps the comparison fair.
    """
    want = costs(expr, sizes)
    if max(want) == min(want):
        steady = max(measured) - min(measured) <= FIXED_BYTES
        return 0.0, 0.0 if steady else slope(sizes, [max(m, 1) for m in measured])
    plain = slope(sizes, want), slope(sizes, measured)
    if abs(plain[0] - plain[1]) <= GROWTH_TOLERANCE:
        return plain
    grown = [max(m - measured[0], 1) for m in measured[1:]]
    return slope(sizes[1:], [w - want[0] for w in want[1:]]), slope(sizes[1:], grown)


def self_compare(bench, sol, size):
    """Port of compare() in stats.ts, for one solution against itself."""
    reps, fresh = (bench.calibrate(sol, size)[k] for k in ("reps", "mutates"))
    ratios = []
    for _ in range(SELF_BLOCKS):
        a, b = (bench.sample(sol, size, reps, fresh)["perCall"] for _ in range(2))
        ratios.append(a / b if random.random() < 0.5 else b / a)
    middle = statistics.median(ratios)
    R = random.Random(1)
    means = sorted(statistics.median(R.choices(ratios, k=len(ratios))) for _ in range(2000))
    return middle, means[50], means[1949]


def growth_sizes(pack, solution):
    if "noGrowth" in pack:
        return []
    return [n for n in pack["sizes"] if n <= solution.get("maxSize", math.inf)][-3:]


def compare_growth(solution, kind, sizes, want, got, values):
    row = {"expected": round(want, 2), "measured": round(got, 2), "sizes": sizes, "values": values}
    if abs(want - got) <= GROWTH_TOLERANCE:
        return row, None
    return row, f"{solution['id']} {kind} {solution[kind]}: expected n^{want:.2f}, measured n^{got:.2f} {sizes} {values}"


def check_memory(slug):
    """Allocation counts do not depend on load, so packs can be measured side by side."""
    pack, bench = load(slug)
    report, problems = {}, []
    for s in pack["solutions"]:
        if sizes := growth_sizes(pack, s):
            # The extension always runs code before this step, which fills caches such as compiled patterns.
            bench.output(s["id"], bench.cases(sizes[0])[0])
            values = [bench.memory(s["id"], n)["bytes"] for n in sizes]
            want, got = memory_slopes(s["cost"]["space"], sizes, values)
            report[f"{s['id']}.space"], problem = compare_growth(s, "space", sizes, want, got, values)
            problems += [problem] if problem else []
    return report, problems


def check_timing(slug):
    pack, bench = load(slug)
    report, problems = {}, []
    for s in pack["solutions"]:
        if sizes := growth_sizes(pack, s):
            plans = [(n, bench.calibrate(s["id"], n)) for n in sizes]
            times = {n: [] for n in sizes}
            for _ in range(5):
                for n, plan in plans:
                    times[n].append(bench.sample(s["id"], n, plan["reps"], plan["mutates"])["perCall"])
            medians = [statistics.median(times[n]) for n in sizes]
            want, got = slope(sizes, costs(s["cost"]["time"], sizes)), slope(sizes, medians)
            values = [round(m * 1e3, 4) for m in medians]
            report[f"{s['id']}.time"], problem = compare_growth(s, "time", sizes, want, got, values)
            problems += [problem] if problem else []
    middle, lo, hi = self_compare(bench, pack["baseline"], pack["sizes"][-1])
    report["self"] = [round(middle, 3), round(lo, 3), round(hi, 3)]
    if not (lo <= 1 <= hi or 0.95 <= middle <= 1.05):
        problems.append(f"self-comparison gave {middle:.3f} [{lo:.3f}, {hi:.3f}]")
    return report, problems


def out_of_time(signum, frame):
    raise TimeoutError(f"a check took over {JOB_SECONDS} s")


def limited(check, *args):
    signal.signal(signal.SIGALRM, out_of_time)
    signal.alarm(JOB_SECONDS)
    try:
        return check(*args)
    finally:
        signal.alarm(0)


def attempt(check, slug):
    try:
        return limited(check, slug)
    except Exception as e:
        return {}, [f"{type(e).__name__}: {e}"]


def try_correctness(job):
    slug, first = job
    start = time.perf_counter()
    try:
        count, problem = limited(check_static, slug) if first is None else limited(check_random, slug, first), None
    except Exception as e:
        count, problem = 0, f"{type(e).__name__}: {str(e)[:400]}"
    return slug, count, problem, time.perf_counter() - start


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slugs", nargs="*")
    parser.add_argument("--only", choices=["correctness", "timing"])
    parser.add_argument("--report", type=Path)
    opts = parser.parse_args()
    slugs = opts.slugs or sorted(p.parent.name for p in PACKS.glob("*/pack.json"))
    results = {slug: {"problems": []} for slug in slugs}
    if opts.only != "timing":
        with ProcessPoolExecutor() as pool:
            jobs = [(slug, first) for slug in slugs for first in (None, *range(0, SMALL_INPUTS, CHUNK))]
            for slug, count, problem, took in pool.map(try_correctness, jobs):
                r = results[slug]
                r["inputs"] = r.get("inputs", 0) + count
                r["seconds"] = round(r.get("seconds", 0) + took, 2)
                if problem and problem not in r["problems"]:
                    results[slug]["problems"].append(problem)
            for slug, (report, problems) in zip(slugs, pool.map(attempt, [check_memory] * len(slugs), slugs)):
                results[slug]["growth"] = report
                results[slug]["problems"] += problems
    if opts.only != "correctness":
        for slug in slugs:
            report, problems = attempt(check_timing, slug)
            results[slug].setdefault("growth", {}).update(report)
            results[slug]["problems"] += problems
    failed = {slug: r["problems"] for slug, r in results.items() if r["problems"]}
    for slug, problems in failed.items():
        print(f"FAIL {slug}")
        for p in problems:
            print(f"  {p}")
    print(f"{len(slugs) - len(failed)} of {len(slugs)} packs pass ({opts.only or 'all checks'})")
    if opts.report:
        opts.report.parent.mkdir(parents=True, exist_ok=True)
        opts.report.write_text(json.dumps({"date": time.strftime("%F %T"), "results": results}, indent=1) + "\n")
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
