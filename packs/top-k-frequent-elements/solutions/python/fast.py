class Solution:
    def topKFrequent(self, nums, k):
        buckets = [[] for _ in range(len(nums) + 1)]
        for x, c in Counter(nums).items():
            buckets[c].append(x)
        out = []
        for b in reversed(buckets):
            for x in b:
                out.append(x)
                if len(out) == k:
                    return out
