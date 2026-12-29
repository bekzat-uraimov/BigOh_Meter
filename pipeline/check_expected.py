"""Compare every solution with the expected outputs in the source zip.

Usage: uv run pipeline/check_expected.py <zip>
"""
import json
import sys
import zipfile

import overrides as ov
import validate


def quad_levels(node):
    """LeetCode's level order of [is leaf, value] pairs, from our nested lists."""
    out, queue = [], [node]
    for x in queue:
        out.append([0, 1] if isinstance(x, list) else [1, int(x)])
        queue += x if isinstance(x, list) else []
    return out


def convert(number, data, want):
    """Give a stored case the shape our pack uses."""
    if number in (141, 142):
        if number == 142:
            want = data[0][want] if isinstance(want, int) and want >= 0 else None
        return [data], want
    if number == 160:
        _, a, b, i, j = data
        return [[a[:i], b[:j], a[i:]]], want or None
    if number == 237:
        i = data[0].index(data[1])
        return [[data[0], i]], want[i:]
    return data, want


# Some outputs use another notation in the source than in our packs.
NOTATION = {
    117: lambda levels: [x for level in levels for x in [*level, "#"]],
    427: quad_levels,
    116: lambda levels: [x for level in levels for x in [*level, "#"]],
}


def main():
    problems = json.loads(zipfile.ZipFile(sys.argv[1]).read("problems.json"))
    checked, wrong = 0, []
    for p in problems:
        slug = p["url"].rstrip("/").split("/")[-1]
        pack, bench = validate.load(slug)
        for case in p["cases"]:
            data = [json.loads(line) for line in case["input"].split("\n")]
            if data in ov.SKIP_KNOWN.get(p["id"], []):
                continue
            data, want = convert(p["id"], data, json.loads(case["expected"]))
            for s in pack["solutions"]:
                got = NOTATION.get(p["id"], lambda x: x)(bench.output(s["id"], data))
                checked += 1
                if not bench.same(data, got, want):
                    wrong.append(f"{slug} {s['id']}: {got} != {want}")
    print("\n".join(wrong))
    print(f"{checked - len(wrong)} of {checked} outputs match")


if __name__ == "__main__":
    main()
