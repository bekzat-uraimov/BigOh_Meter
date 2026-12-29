class Solution:
    def longestConsecutive(self, nums):
        best = 0
        for x in nums:
            if x - 1 not in nums:
                y = x
                while y + 1 in nums:
                    y += 1
                best = max(best, y - x + 1)
        return best
