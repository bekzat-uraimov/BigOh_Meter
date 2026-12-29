class Solution:
    def isMatch(self, s, p):
        dp = [True] + [False] * len(p)
        for j in range(2, len(p) + 1):
            dp[j] = p[j - 1] == '*' and dp[j - 2]
        for ch in s:
            new = [False] * (len(p) + 1)
            for j in range(1, len(p) + 1):
                if p[j - 1] == '*':
                    new[j] = new[j - 2] or (p[j - 2] in (ch, '.') and dp[j])
                else:
                    new[j] = p[j - 1] in (ch, '.') and dp[j - 1]
            dp = new
        return dp[-1]
