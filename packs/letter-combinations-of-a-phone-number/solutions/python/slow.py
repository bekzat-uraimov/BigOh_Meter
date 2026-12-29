class Solution:
    def letterCombinations(self, digits):
        if not digits:
            return []
        group = dict(zip('abcdefghijklmnopqrstuvwxyz', '22233344455566677778889999'))
        out = []
        for p in itertools.product('abcdefghijklmnopqrstuvwxyz', repeat=len(digits)):
            if all(group[ch] == d for ch, d in zip(p, digits)):
                out.append(''.join(p))
        return out
