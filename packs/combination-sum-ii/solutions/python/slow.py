class Solution:
    def combinationSum2(self, candidates, target):
        out = set()
        for mask in range(1 << len(candidates)):
            pick = [x for i, x in enumerate(candidates) if mask >> i & 1]
            if sum(pick) == target:
                out.add(tuple(sorted(pick)))
        return [list(t) for t in out]
