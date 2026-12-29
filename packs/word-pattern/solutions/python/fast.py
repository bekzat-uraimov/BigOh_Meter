class Solution:
    def wordPattern(self, pattern, s):
        words = s.split()
        if len(words) != len(pattern):
            return False
        a, b = {}, {}
        for p, w in zip(pattern, words):
            if a.setdefault(p, w) != w or b.setdefault(w, p) != p:
                return False
        return True
