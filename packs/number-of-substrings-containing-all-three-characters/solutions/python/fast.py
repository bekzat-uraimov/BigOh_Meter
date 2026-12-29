class Solution:
    def numberOfSubstrings(self, s):
        last, c = {'a': -1, 'b': -1, 'c': -1}, 0
        for i, ch in enumerate(s):
            last[ch] = i
            c += 1 + min(last.values())
        return c
