class Solution:
    def majorityElement(self, nums):
        for x in nums:
            c = 0
            for y in nums:
                if x == y:
                    c += 1
            if c > len(nums) // 2:
                return x
