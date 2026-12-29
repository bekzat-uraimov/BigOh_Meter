class Solution:
    def maxLevelSum(self, root):
        best, ans, level, d = float('-inf'), 0, [root], 1
        while level:
            s = sum(x.val for x in level)
            if s > best:
                best, ans = s, d
            level = [c for x in level for c in (x.left, x.right) if c]
            d += 1
        return ans
