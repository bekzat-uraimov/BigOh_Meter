class Solution:
    def generateTrees(self, n):
        memo = {}
        def go(l, r):
            if l > r:
                return [None]
            if (l, r) not in memo:
                memo[l, r] = [TreeNode(m, a, b) for m in range(l, r + 1) for a in go(l, m - 1) for b in go(m + 1, r)]
            return memo[l, r]
        return go(1, n)
