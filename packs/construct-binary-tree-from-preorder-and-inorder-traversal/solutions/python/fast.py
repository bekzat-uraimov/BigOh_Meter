class Solution:
    def buildTree(self, preorder, inorder):
        pos = {v: i for i, v in enumerate(inorder)}
        it = iter(preorder)
        def build(l, r):
            if l > r:
                return None
            node = TreeNode(next(it))
            m = pos[node.val]
            node.left = build(l, m - 1)
            node.right = build(m + 1, r)
            return node
        return build(0, len(inorder) - 1)
