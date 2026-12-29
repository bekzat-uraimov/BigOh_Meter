class Solution:
    def minSteps(self, s, t):
        pool, c = list(t), 0
        for ch in s:
            for i in range(len(pool)):
                if pool[i] == ch:
                    pool.pop(i)
                    break
            else:
                c += 1
        return c
