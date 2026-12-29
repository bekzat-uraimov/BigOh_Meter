class Solution:
    def kthSmallest(self, matrix, k):
        n = len(matrix)
        l, r = matrix[0][0], matrix[-1][-1]
        while l < r:
            m = (l + r) // 2
            c, j = 0, n - 1
            for row in matrix:
                while j >= 0 and row[j] > m:
                    j -= 1
                c += j + 1
            if c >= k:
                r = m
            else:
                l = m + 1
        return l
