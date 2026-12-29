import functools
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "extension/python"))
import harness  # noqa: E402

PRELUDE = (ROOT / "extension/python/prelude.py").read_text()


def bench(code, slug="two-sum", **options):
    folder = ROOT / "packs" / slug
    pack = json.loads((folder / "pack.json").read_text())
    sources = {s["id"]: (folder / s["files"]["python"]).read_text() for s in pack["solutions"]}
    return harness.Bench(pack, (folder / "generator.py").read_text(), {**sources, "you": code}, PRELUDE, **options)


@pytest.fixture(autouse=True)
def keep_cache_wrapper():
    original = functools._lru_cache_wrapper
    yield
    functools._lru_cache_wrapper = original


@pytest.mark.parametrize("kind, data", [
    ("ListNode", [1, 2, 3]),
    ("ListNode", []),
    ("TreeNode", [5, 4, 8, 11, None, 13, 4]),
    ("TreeNode", []),
    ("RandomListNode", [[7, None], [13, 0], [11, 2]]),
    ("GraphNode", [[2, 4], [1, 3], [2, 4], [1, 3]]),
    ("GraphNode", []),
])
def test_nodes_survive_a_round_trip(kind, data):
    assert harness.dump(kind, harness.BUILDERS[kind](data)) == data


def test_cyclic_list_points_back():
    head = harness.build_cyclic([[3, 2, 0], 1])
    assert head.next.next.next is head.next


def test_prelude_offers_names_without_imports():
    code = """
@cache
def helper(x): return x
class Solution:
    def twoSum(self, nums: List[int], target: int) -> Optional[list[int]]:
        q = deque(); heapq.heappush([], 1); bisect.bisect_left(nums, 1); bisect_left(nums, 1)
        assert pow(2, 3, 5) == 3 and gcd(4, 6) == 2 and math.inf == inf and Counter('a')['a'] == 1
        d = defaultdict(int)
        for i, x in enumerate(nums):
            if target - x in d: return [d[target - x], helper(i)]
            d[x] = i
"""
    assert bench(code).check("you") == {"ok": True}


def test_any_index_order_is_accepted():
    code = """
class Solution:
    def twoSum(self, nums, target):
        return tuple(next([j, i] for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[i] + nums[j] == target))
"""
    assert bench(code).check("you")["ok"]


def test_wrong_answer_shows_the_input():
    result = bench("class Solution:\n    def twoSum(self, nums, target): return [0, 0]").check("you")
    assert not result["ok"]
    assert result["got"] == "[0, 0]"


def test_an_exception_is_not_a_wrong_answer():
    result = bench("class Solution:\n    def twoSum(self, nums, target): return nums[len(nums)]").check("you")
    assert result["raised"].startswith("IndexError")
    assert "got" not in result


def test_missing_module_is_an_error():
    with pytest.raises(ModuleNotFoundError):
        bench("import sortedcontainers_missing\nclass Solution: pass").check("you")


SORTS_INPUT = """
class Solution:
    def maxSubArray(self, nums):
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        nums.sort()
        return best
"""


def test_changing_the_input_is_noticed_and_undone():
    b = bench(SORTS_INPUT, "maximum-subarray")
    size = b.pack["sizes"][1]
    before = json.dumps(b.cases(size))

    assert b.check("you") == {"ok": True}
    assert b.calibrate("you", size)["mutates"]
    assert not b.calibrate("fast", size)["mutates"]
    b.sample("you", size, 3, True)
    assert json.dumps(b.cases(size)) == before


def test_sample_reports_time_per_call():
    b = bench(SORTS_INPUT, "maximum-subarray")
    reply = b.sample("fast", b.pack["sizes"][0], 10, False)
    assert reply["perCall"] == pytest.approx(reply["seconds"] / 10)


@pytest.mark.parametrize("maxsize", [None, 2, 0])
def test_python_cache_behaves_like_the_real_one(maxsize):
    def calls(decorator):
        seen = []

        @decorator
        def f(x, y=0):
            seen.append((x, y))
            return x + y
        out = [f(x) for x in (1, 2, 1, 3, 1, 2)] + [f(1, y=2), f(1, y=2)]
        info = f.cache_info()
        f.cache_clear()
        return out, seen, info, f.cache_info()

    real = calls(functools.lru_cache(maxsize))
    functools._lru_cache_wrapper = harness.python_cache_wrapper
    assert calls(functools.lru_cache(maxsize)) == real


def test_module_level_cache_does_not_carry_between_samples():
    b = bench("""
seen = []
class Solution:
    def twoSum(self, nums, target):
        seen.append(1)
        assert len(seen) == 1
""")
    b.sample("you", 100, 1, False)
    b.sample("you", 100, 1, False)


def test_handle_turns_exceptions_into_errors():
    reply = json.loads(harness.handle(json.dumps({"op": "sample", "sol": "x", "size": 1, "reps": 1, "fresh": False})))
    assert "error" in reply


def test_unlink_cuts_every_link_even_in_a_cycle():
    head = harness.build_cyclic([[1, 2, 3], 0])
    second = head.next
    harness.unlink([[head]])
    assert vars(head) == vars(second) == {}


def test_a_solution_that_returns_its_input_can_be_timed_again():
    code = "class Solution:\n    def sortList(self, head): return head"
    b = bench(code, "sort-list")
    plan = b.calibrate("you", 1300)
    assert not plan["mutates"]
    assert b.sample("you", 1300, 5, False)["seconds"] > 0
