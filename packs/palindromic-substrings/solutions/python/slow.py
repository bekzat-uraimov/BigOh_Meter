class Solution:
    def countSubstrings(self, s):
        total = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                a, b = i, j
                while a < b and s[a] == s[b]:
                    a, b = a + 1, b - 1
                total += a >= b
        return total
