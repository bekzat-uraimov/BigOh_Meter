class Solution:
    def combinationSum(self, candidates, target):
        candidates.sort()
        out, cur = [], []
        def go(i, left):
            if left == 0:
                out.append(cur[:])
                return
            for j in range(i, len(candidates)):
                if candidates[j] > left:
                    break
                cur.append(candidates[j])
                go(j, left - candidates[j])
                cur.pop()
        go(0, target)
        return out
