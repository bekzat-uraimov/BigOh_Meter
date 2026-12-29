class Solution:
    def coinChange(self, coins, amount):
        def go(a):
            if a == 0:
                return 0
            best = float('inf')
            for c in coins:
                if c <= a:
                    best = min(best, go(a - c) + 1)
            return best
        r = go(amount)
        return r if r < float('inf') else -1
