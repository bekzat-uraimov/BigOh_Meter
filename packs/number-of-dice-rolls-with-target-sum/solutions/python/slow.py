class Solution:
    def numRollsToTarget(self, n, k, target):
        def go(d, left):
            if d == 0:
                return int(left == 0)
            return sum(go(d - 1, left - f) for f in range(1, k + 1))
        return go(n, target) % (10**9 + 7)
