class Solution:
    def validPalindrome(self, s):
        def ok(l, r):
            while l < r and s[l] == s[r]:
                l += 1
                r -= 1
            return l, r
        l, r = ok(0, len(s) - 1)
        if l >= r:
            return True
        a, b = ok(l + 1, r)
        c, d = ok(l, r - 1)
        return a >= b or c >= d
