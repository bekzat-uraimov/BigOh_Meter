class Solution:
    def maxProfit(self, prices):
        def one(l, r):
            low, best = float('inf'), 0
            for i in range(l, r):
                low = min(low, prices[i])
                best = max(best, prices[i] - low)
            return best
        return max(one(0, i) + one(i, len(prices)) for i in range(len(prices)))
