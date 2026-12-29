class Solution:
    def thirdMax(self, nums):
        d = []
        for x in nums:
            if x not in d:
                d.append(x)
        d.sort()
        return d[-3] if len(d) > 2 else d[-1]
