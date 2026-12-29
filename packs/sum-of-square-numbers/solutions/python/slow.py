class Solution:
    def judgeSquareSum(self, c):
        r = int(c ** .5) + 1
        for a in range(r + 1):
            for b in range(a + 1):
                if a * a + b * b == c:
                    return True
        return False
