class Solution:
    def findNumberOfLIS(self, nums):
        size, cnt = [1] * len(nums), [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    if size[j] + 1 > size[i]:
                        size[i], cnt[i] = size[j] + 1, cnt[j]
                    elif size[j] + 1 == size[i]:
                        cnt[i] += cnt[j]
        return sum(c for s, c in zip(size, cnt) if s == max(size))
