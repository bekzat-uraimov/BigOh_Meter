class Solution:
    def mostWordsFound(self, sentences):
        best = 0
        for s in sentences:
            c = 1
            while ' ' in s:
                s = s[s.index(' ') + 1:]
                c += 1
            best = max(best, c)
        return best
