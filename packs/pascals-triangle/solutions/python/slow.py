class Solution:
    def generate(self, numRows):
        out = []
        for n in range(numRows):
            row = []
            for k in range(n + 1):
                top = bottom = 1
                for i in range(k):
                    top *= n - i
                    bottom *= i + 1
                row.append(top // bottom)
            out.append(row)
        return out
