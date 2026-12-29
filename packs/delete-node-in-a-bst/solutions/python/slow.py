class Solution:
    def deleteNode(self, root, key):
        def walk(x):
            return walk(x.left) + [x.val] + walk(x.right) if x else []
        vals = [v for v in walk(root) if v != key]
        def build(l, r):
            if l > r:
                return None
            m = (l + r) // 2
            return TreeNode(vals[m], build(l, m - 1), build(m + 1, r))
        return build(0, len(vals) - 1)
