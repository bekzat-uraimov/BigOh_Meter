class Solution:
    def firstUniqChar(self, s):
        for i in range(len(s)):
            for j in range(len(s)):
                if i != j and s[i] == s[j]:
                    break
            else:
                return i
        return -1
