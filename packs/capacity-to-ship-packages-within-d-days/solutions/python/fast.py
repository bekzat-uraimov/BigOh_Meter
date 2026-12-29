class Solution:
    def shipWithinDays(self, weights, days):
        l, r = max(weights), sum(weights)
        while l < r:
            m = (l + r) // 2
            need, load = 1, 0
            for w in weights:
                if load + w > m:
                    need += 1
                    load = 0
                load += w
            if need <= days:
                r = m
            else:
                l = m + 1
        return l
