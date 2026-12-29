class Solution:
    def arrayStringsAreEqual(self, word1, word2):
        a, b = (c for w in word1 for c in w), (c for w in word2 for c in w)
        return all(x == y for x, y in itertools.zip_longest(a, b))
