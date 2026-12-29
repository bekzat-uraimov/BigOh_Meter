class Solution:
    def repeatedSubstringPattern(self, s):
        for k in range(1, len(s) // 2 + 1):
            if all(s[i] == s[i % k] for i in range(len(s))) and len(s) % k == 0:
                return True
        return False
