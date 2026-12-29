class Solution:
    def maxProfit(self, prices):
        def go(i, held):
            if i >= len(prices):
                return 0
            skip = go(i + 1, held)
            return max(skip, prices[i] + go(i + 2, False)) if held else max(skip, go(i + 1, True) - prices[i])
        return go(0, False)
