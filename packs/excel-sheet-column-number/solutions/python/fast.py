class Solution:
    def titleToNumber(self, columnTitle):
        x = 0
        for ch in columnTitle:
            x = x * 26 + ord(ch) - 64
        return x
