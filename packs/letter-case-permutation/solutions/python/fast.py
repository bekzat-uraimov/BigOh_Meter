class Solution:
    def letterCasePermutation(self, s):
        out = ['']
        for ch in s:
            out = [w + c for w in out for c in ({ch.lower(), ch.upper()} if ch.isalpha() else ch)]
        return out
