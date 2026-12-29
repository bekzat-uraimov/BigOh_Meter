class Solution:
    def deleteAndEarn(self, nums):
        c = Counter(nums)
        a = b = 0
        for x in range(1, max(nums) + 1):
            a, b = b, max(b, a + x * c.get(x, 0))
        return b
