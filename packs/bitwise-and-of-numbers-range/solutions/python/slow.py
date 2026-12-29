class Solution:
    def rangeBitwiseAnd(self, left, right):
        x = left
        for v in range(left + 1, right + 1):
            x &= v
        return x
