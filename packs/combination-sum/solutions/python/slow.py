class Solution:
    def combinationSum(self, candidates, target):
        out = set()
        def go(cur, left):
            if left == 0:
                out.add(tuple(sorted(cur)))
            elif left > 0:
                for c in candidates:
                    go(cur + [c], left - c)
        go([], target)
        return [list(t) for t in out]
