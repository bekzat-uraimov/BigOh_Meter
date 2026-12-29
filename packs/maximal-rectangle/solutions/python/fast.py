class Solution:
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0
        h, best = [0] * (len(matrix[0]) + 1), 0
        for row in matrix:
            for j, x in enumerate(row):
                h[j] = h[j] + 1 if x == '1' else 0
            st = [-1]
            for j, x in enumerate(h):
                while h[st[-1]] > x:
                    k = h[st.pop()]
                    best = max(best, k * (j - st[-1] - 1))
                st.append(j)
        return best
