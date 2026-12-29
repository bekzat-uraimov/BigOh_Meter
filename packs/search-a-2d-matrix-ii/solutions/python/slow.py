class Solution:
    def searchMatrix(self, matrix, target):
        for row in matrix:
            for x in row:
                if x == target:
                    return True
        return False
