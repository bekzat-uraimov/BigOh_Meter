class Solution:
    def lexicalOrder(self, n):
        out = []
        for x in range(1, n + 1):
            i = 0
            while i < len(out) and out[i] < str(x):
                i += 1
            out.insert(i, str(x))
        return [int(s) for s in out]
