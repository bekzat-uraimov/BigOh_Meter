class Solution:
    def arrayPairSum(self, nums):
        a, total = list(nums), 0
        while a:
            x = min(a)
            a.remove(x)
            total += x
            a.remove(min(a))
        return total
