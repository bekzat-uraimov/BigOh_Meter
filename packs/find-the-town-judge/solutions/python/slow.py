class Solution:
    def findJudge(self, n, trust):
        for x in range(1, n + 1):
            if all(a != x for a, b in trust) and sum(1 for a, b in trust if b == x) == n - 1:
                return x
        return -1
