class Solution:
    def combine(self, n, k):
        out = []
        for mask in range(1 << n):
            pick = [i + 1 for i in range(n) if mask >> i & 1]
            if len(pick) == k:
                out.append(pick)
        return out
