class Solution:
    def minCostClimbingStairs(self, cost):
        def go(i):
            if i >= len(cost):
                return 0
            return cost[i] + min(go(i + 1), go(i + 2))
        return min(go(0), go(1))
