class Solution:
    def topKFrequent(self, nums, k):
        found = []
        for x in sorted(set(nums)):
            times = 0
            for y in nums:
                if y == x:
                    times += 1
            found.append((times, x))
        found.sort(reverse=True)
        return [x for _, x in found[:k]]
