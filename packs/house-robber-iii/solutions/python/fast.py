class Solution:
    def rob(self, root):
        def go(x):
            if not x:
                return 0, 0
            a, b = go(x.left), go(x.right)
            return x.val + a[1] + b[1], max(a) + max(b)
        return max(go(root))
