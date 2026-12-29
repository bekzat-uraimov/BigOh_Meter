class Solution:
    def majorityElement(self, nums):
        out = []
        for x in nums:
            if x not in out and nums.count(x) > len(nums) // 3:
                out.append(x)
        return out
