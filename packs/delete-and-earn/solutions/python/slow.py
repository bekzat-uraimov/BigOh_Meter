class Solution:
    def deleteAndEarn(self, nums):
        vals = sorted(set(nums))
        def go(i):
            if i >= len(vals):
                return 0
            j = i + 2 if i + 1 < len(vals) and vals[i + 1] == vals[i] + 1 else i + 1
            return max(go(i + 1), vals[i] * nums.count(vals[i]) + go(j))
        return go(0)
