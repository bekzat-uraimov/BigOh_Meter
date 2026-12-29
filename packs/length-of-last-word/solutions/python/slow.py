class Solution:
    def lengthOfLastWord(self, s):
        last = cur = 0
        for ch in s:
            if ch == ' ':
                cur = 0
            else:
                cur += 1
                last = cur
        return last
