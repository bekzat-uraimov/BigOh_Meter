class Solution:
    def insertIntoBST(self, root, val):
        def walk(x):
            return walk(x.left) + [x.val] + walk(x.right) if x else []
        vals = sorted(walk(root) + [val])
        def build(l, r):
            if l > r:
                return None
            m = (l + r) // 2
            return TreeNode(vals[m], build(l, m - 1), build(m + 1, r))
        return build(0, len(vals) - 1)
