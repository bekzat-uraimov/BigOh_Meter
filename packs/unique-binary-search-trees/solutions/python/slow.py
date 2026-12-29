class Solution:
    def numTrees(self, n):
        if n < 2:
            return 1
        return sum(self.numTrees(i) * self.numTrees(n - 1 - i) for i in range(n))
