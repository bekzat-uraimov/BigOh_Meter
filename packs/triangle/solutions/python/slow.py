class Solution:
    def minimumTotal(self, triangle):
        def go(i, j):
            if i == len(triangle):
                return 0
            return triangle[i][j] + min(go(i + 1, j), go(i + 1, j + 1))
        return go(0, 0)
