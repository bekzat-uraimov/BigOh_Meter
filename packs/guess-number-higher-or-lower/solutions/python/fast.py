class Solution:
    def guessNumber(self, n):
        l, r = 1, n
        while l < r:
            m = (l + r) // 2
            if guess(m) <= 0:
                r = m
            else:
                l = m + 1
        return l
