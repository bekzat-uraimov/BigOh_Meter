class Solution:
    def mincostTickets(self, days, costs):
        def go(i):
            if i == len(days):
                return 0
            best = float('inf')
            for c, length in zip(costs, (1, 7, 30)):
                j = i
                while j < len(days) and days[j] < days[i] + length:
                    j += 1
                best = min(best, c + go(j))
            return best
        return go(0)
