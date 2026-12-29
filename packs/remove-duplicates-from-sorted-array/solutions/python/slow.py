class Solution:
    def removeDuplicates(self, nums):
        seen = []
        for x in nums:
            if x not in seen:
                seen.append(x)
        nums[:len(seen)] = seen
        return len(seen)
