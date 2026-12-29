class Solution:
    def maxScore(self, s):
        cur, best = s.count('1'), 0
        for ch in s[:-1]:
            cur += 1 if ch == '0' else -1
            if cur > best:
                best = cur
        return best
