class Solution:
    def partition(self, s):
        n = len(s)
        pal = [[False] * (n + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])
        ways = [[] for _ in range(n)] + [[[]]]
        for i in range(n - 1, -1, -1):
            ways[i] = [[s[i:j + 1]] + rest for j in range(i, n) if pal[i][j] for rest in ways[j + 1]]
        return ways[0]
