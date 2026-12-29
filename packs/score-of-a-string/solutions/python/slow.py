class Solution:
    def scoreOfString(self, s):
        abc, total = 'abcdefghijklmnopqrstuvwxyz', 0
        while len(s) > 1:
            i = j = 0
            while abc[i] != s[0]:
                i += 1
            while abc[j] != s[1]:
                j += 1
            total += abs(i - j)
            s = s[1:]
        return total
