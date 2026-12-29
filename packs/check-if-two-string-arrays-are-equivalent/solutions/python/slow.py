class Solution:
    def arrayStringsAreEqual(self, word1, word2):
        def at(words, i):
            for w in words:
                if i < len(w):
                    return w[i]
                i -= len(w)
            return None
        i = 0
        while True:
            x, y = at(word1, i), at(word2, i)
            if x != y:
                return False
            if x is None:
                return True
            i += 1
