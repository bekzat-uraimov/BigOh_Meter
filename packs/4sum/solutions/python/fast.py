class Solution:
    def fourSum(self, nums, target):
        nums.sort()
        n, out = len(nums), []
        for i in range(n - 3):
            if i and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                l, r, need = j + 1, n - 1, target - nums[i] - nums[j]
                if nums[l] + nums[l + 1] > need or nums[r] + nums[r - 1] < need:
                    continue
                while l < r:
                    s = nums[l] + nums[r]
                    if s < need:
                        l += 1
                    elif s > need:
                        r -= 1
                    else:
                        out.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
        return out
