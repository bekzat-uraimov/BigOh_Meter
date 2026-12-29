class Solution:
    def customSortString(self, order, s):
        c = Counter(s)
        out = [ch * c.pop(ch, 0) for ch in order]
        return ''.join(out) + ''.join(ch * k for ch, k in c.items())
