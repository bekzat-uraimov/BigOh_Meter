class Solution:
    def generate(self, numRows):
        out = [[1]]
        for _ in range(numRows - 1):
            p = out[-1]
            out.append([1] + [p[i] + p[i + 1] for i in range(len(p) - 1)] + [1])
        return out
