class Solution:
    def countAndSay(self, n):
        s = '1'
        for _ in range(n - 1):
            out = ''
            while s:
                k = 1
                while k < len(s) and s[k] == s[0]:
                    k += 1
                out = out + str(k) + s[0]
                s = s[k:]
            s = out
        return s
