class Solution:
    def arrayPairSum(self, nums):
        cnt = Counter(nums)
        total, take = 0, True
        for x in range(min(nums), max(nums) + 1):
            c = cnt.get(x, 0)
            if c:
                total += x * ((c + take) // 2)
                if c % 2:
                    take = not take
        return total
