class Solution:
    def threeSumClosest(self, nums, target):
        best = sum(nums[:3])
        for i in range(len(nums)):
            for j in range(i):
                for k in range(j):
                    s = nums[i] + nums[j] + nums[k]
                    if abs(s - target) < abs(best - target):
                        best = s
        return best
