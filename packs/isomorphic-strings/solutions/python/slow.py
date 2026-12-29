class Solution:
    def isIsomorphic(self, s, t):
        for i in range(len(s)):
            for j in range(i):
                if (s[i] == s[j]) != (t[i] == t[j]):
                    return False
        return True
