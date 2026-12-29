class Solution:
    def isInterleave(self, s1, s2, s3):
        if len(s1) + len(s2) != len(s3):
            return False
        def go(i, j):
            if i + j == len(s3):
                return True
            ch = s3[i + j]
            return (i < len(s1) and s1[i] == ch and go(i + 1, j)) or (j < len(s2) and s2[j] == ch and go(i, j + 1))
        return go(0, 0)
