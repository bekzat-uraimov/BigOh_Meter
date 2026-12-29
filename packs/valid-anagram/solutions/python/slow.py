class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        pool = list(t)
        for ch in s:
            for i in range(len(pool)):
                if pool[i] == ch:
                    pool.pop(i)
                    break
            else:
                return False
        return True
