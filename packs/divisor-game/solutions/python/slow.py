class Solution:
    def divisorGame(self, n):
        win = [False] * (n + 1)
        for x in range(2, n + 1):
            for d in range(1, x):
                if x % d == 0 and not win[x - d]:
                    win[x] = True
                    break
        return win[n]
