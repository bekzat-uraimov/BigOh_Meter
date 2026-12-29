class Solution:
    def largestDivisibleSubset(self, nums):
        nums.sort()
        def go(i, cur):
            if i == len(nums):
                return cur
            best = go(i + 1, cur)
            if not cur or nums[i] % cur[-1] == 0:
                other = go(i + 1, cur + [nums[i]])
                if len(other) > len(best):
                    best = other
            return best
        return go(0, [])
