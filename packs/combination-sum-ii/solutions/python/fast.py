class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort()
        out, cur = [], []
        def go(i, left):
            if left == 0:
                out.append(cur[:])
                return
            for j in range(i, len(candidates)):
                if candidates[j] > left:
                    break
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                cur.append(candidates[j])
                go(j + 1, left - candidates[j])
                cur.pop()
        go(0, target)
        return out
