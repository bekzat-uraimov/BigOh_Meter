class Solution:
    def isBalanced(self, root):
        def h(x):
            if not x:
                return 0
            a = h(x.left)
            b = h(x.right) if a >= 0 else -1
            return 1 + max(a, b) if a >= 0 and b >= 0 and abs(a - b) < 2 else -1
        return h(root) >= 0
