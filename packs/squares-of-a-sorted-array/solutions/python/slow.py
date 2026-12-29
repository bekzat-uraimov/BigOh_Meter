class Solution:
    def sortedSquares(self, nums):
        out = [x * x for x in nums]
        for i in range(1, len(out)):
            x, j = out[i], i
            while j and out[j - 1] > x:
                out[j] = out[j - 1]
                j -= 1
            out[j] = x
        return out
