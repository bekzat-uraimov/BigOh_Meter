class Solution:
    def mostCommonWord(self, paragraph, banned):
        words = ''.join(ch.lower() if ch.isalpha() else ' ' for ch in paragraph).split()
        best, most = '', 0
        for w in words:
            if w in banned:
                continue
            times = 0
            for x in words:
                if x == w:
                    times += 1
            if times > most:
                best, most = w, times
        return best
