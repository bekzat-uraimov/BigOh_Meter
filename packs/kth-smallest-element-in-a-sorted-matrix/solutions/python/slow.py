class Solution:
    def kthSmallest(self, matrix, k):
        vals = [x for row in matrix for x in row]
        for _ in range(k - 1):
            vals.remove(min(vals))
        return min(vals)
