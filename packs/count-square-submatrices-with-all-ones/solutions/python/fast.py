class Solution:
    def countSquares(self, matrix):
        dp, total = [0] * (len(matrix[0]) + 1), 0
        for row in matrix:
            diag = 0
            for j, x in enumerate(row, 1):
                cur = 1 + min(diag, dp[j], dp[j - 1]) if x else 0
                diag, dp[j] = dp[j], cur
                total += cur
        return total
