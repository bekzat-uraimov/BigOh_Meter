class Solution:
    def detectCapitalUse(self, word):
        n = len(word)
        for i in range(1, n):
            for j in range(1, i):
                if word[i].isupper() != word[j].isupper():
                    return False
        return n < 2 or word[0].isupper() or not word[1].isupper()
