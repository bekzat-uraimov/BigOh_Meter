class Solution:
    def frequencySort(self, s):
        res = ''
        while s:
            best = max(set(s), key=lambda ch: (s.count(ch), ch))
            res = res + best * s.count(best)
            s = s.replace(best, '')
        return res
