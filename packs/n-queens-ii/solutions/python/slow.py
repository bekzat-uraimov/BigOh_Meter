class Solution:
    def totalNQueens(self, n):
        total = 0
        for p in itertools.permutations(range(n)):
            if len({p[i] + i for i in range(n)}) == n and len({p[i] - i for i in range(n)}) == n:
                total += 1
        return total
