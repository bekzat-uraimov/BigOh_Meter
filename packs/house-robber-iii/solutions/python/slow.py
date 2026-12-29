class Solution:
    def rob(self, root):
        if not root:
            return 0
        take = root.val
        for c in (root.left, root.right):
            if c:
                take += self.rob(c.left) + self.rob(c.right)
        return max(take, self.rob(root.left) + self.rob(root.right))
