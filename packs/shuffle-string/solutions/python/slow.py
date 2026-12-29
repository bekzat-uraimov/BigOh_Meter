class Solution:
    def restoreString(self, s, indices):
        res = ''
        for i in range(len(s)):
            for j in range(len(s)):
                if indices[j] == i:
                    res = res + s[j]
        return res
