class Solution:
    def largestDivisibleSubset(self, nums):
        nums.sort()
        size, prev, top = [1] * len(nums), [-1] * len(nums), 0
        for i, x in enumerate(nums):
            for j in range(i):
                if size[j] >= size[i] and x % nums[j] == 0:
                    size[i], prev[i] = size[j] + 1, j
            if size[i] > size[top]:
                top = i
        out = []
        while top >= 0:
            out.append(nums[top])
            top = prev[top]
        return out[::-1]
