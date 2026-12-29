class Solution:
    def summaryRanges(self, nums):
        out = []
        for x in nums:
            if x - 1 not in nums:
                y = x
                while y + 1 in nums:
                    y += 1
                out.append(str(x) if x == y else f'{x}->{y}')
        return out
