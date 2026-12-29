class Solution:
    def combinationSum3(self, k, n):
        return [list(p) for p in itertools.product(range(1, 10), repeat=k)
                if sum(p) == n and all(a < b for a, b in zip(p, p[1:]))]
