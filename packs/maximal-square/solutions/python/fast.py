class Solution:
    def maximalSquare(self, matrix):
        dp, best = [0] * (len(matrix[0]) + 1), 0
        for row in matrix:
            diag = 0
            for j, x in enumerate(row, 1):
                cur = 1 + min(diag, dp[j], dp[j - 1]) if x == '1' else 0
                diag, dp[j] = dp[j], cur
                best = max(best, cur)
        return best * best
