class Solution:
    def findClosestElements(self, arr, k, x):
        pool, out = list(arr), []
        for _ in range(k):
            best = min(pool, key=lambda v: (abs(v - x), v))
            pool.remove(best)
            out.append(best)
        return sorted(out)
