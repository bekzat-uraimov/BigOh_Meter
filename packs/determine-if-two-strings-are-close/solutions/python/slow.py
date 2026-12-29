class Solution:
    def closeStrings(self, word1, word2):
        if len(word1) != len(word2) or any(ch not in word2 for ch in word1) or any(ch not in word1 for ch in word2):
            return False
        def counts(w):
            out = []
            for i in range(len(w)):
                c = 0
                for ch in w:
                    c += ch == w[i]
                out.append(c)
            return sorted(out)
        return counts(word1) == counts(word2)
