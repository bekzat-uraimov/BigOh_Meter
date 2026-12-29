class Solution:
    def detectCapitalUse(self, word):
        c = sum(ch.isupper() for ch in word)
        return c in (0, len(word)) or (c == 1 and word[0].isupper())
