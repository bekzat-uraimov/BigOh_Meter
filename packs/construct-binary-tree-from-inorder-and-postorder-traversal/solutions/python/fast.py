class Solution:
    def buildTree(self, inorder, postorder):
        pos = {v: i for i, v in enumerate(inorder)}
        it = reversed(postorder)
        def build(l, r):
            if l > r:
                return None
            node = TreeNode(next(it))
            m = pos[node.val]
            node.right = build(m + 1, r)
            node.left = build(l, m - 1)
            return node
        return build(0, len(inorder) - 1)
