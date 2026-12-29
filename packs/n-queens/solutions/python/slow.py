class Solution:
    def solveNQueens(self, n):
        out = []
        for p in itertools.permutations(range(n)):
            if len({p[i] + i for i in range(n)}) == n and len({p[i] - i for i in range(n)}) == n:
                out.append(['.' * k + 'Q' + '.' * (n - k - 1) for k in p])
        return out
