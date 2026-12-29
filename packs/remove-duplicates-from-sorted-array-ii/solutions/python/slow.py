class Solution:
    def removeDuplicates(self, nums):
        kept = []
        for x in nums:
            if kept.count(x) < 2:
                kept.append(x)
        nums[:len(kept)] = kept
        return len(kept)
