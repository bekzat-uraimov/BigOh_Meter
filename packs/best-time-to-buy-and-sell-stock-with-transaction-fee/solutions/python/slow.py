class Solution:
    def maxProfit(self, prices, fee):
        best = [0] * (len(prices) + 1)
        for i in range(len(prices)):
            best[i + 1] = best[i]
            for j in range(i):
                best[i + 1] = max(best[i + 1], best[j] + prices[i] - prices[j] - fee)
        return best[-1]
