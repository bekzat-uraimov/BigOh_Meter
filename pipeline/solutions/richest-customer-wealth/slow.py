class Solution:
    def maximumWealth(self, accounts):
        def wealth(a):
            total = 0
            for x in a:
                total += x
            return total
        for a in accounts:
            if all(wealth(a) >= wealth(b) for b in accounts):
                return wealth(a)
