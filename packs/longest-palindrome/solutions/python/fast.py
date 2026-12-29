class Solution:
    def longestPalindrome(self, s):
        odd = sum(c % 2 for c in Counter(s).values())
        return len(s) - odd + (odd > 0)
