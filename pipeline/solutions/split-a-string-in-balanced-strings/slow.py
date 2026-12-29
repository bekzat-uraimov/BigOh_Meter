class Solution:
    def balancedStringSplit(self, s):
        parts = 0
        for end in range(len(s)):
            balance = 0
            for i in range(end + 1):
                balance += 1 if s[i] == 'L' else -1
            parts += balance == 0
        return parts
