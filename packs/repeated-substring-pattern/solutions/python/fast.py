class Solution:
    def repeatedSubstringPattern(self, s):
        n, k = len(s), 0
        fail = [0] * n
        for i in range(1, n):
            while k and s[i] != s[k]:
                k = fail[k - 1]
            if s[i] == s[k]:
                k += 1
            fail[i] = k
        return k > 0 and n % (n - k) == 0
