class Solution:
    def letterCasePermutation(self, s):
        out = set()
        for p in itertools.product((0, 1), repeat=len(s)):
            out.add(''.join(ch.upper() if b else ch.lower() for ch, b in zip(s, p)))
        return list(out)
