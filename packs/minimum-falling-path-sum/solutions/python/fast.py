class Solution:
    def minFallingPathSum(self, matrix):
        dp = matrix[0]
        for row in matrix[1:]:
            dp = [x + min(dp[max(0, j - 1):j + 2]) for j, x in enumerate(row)]
        return min(dp)
