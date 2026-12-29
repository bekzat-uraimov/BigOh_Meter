class Solution:
    def bstFromPreorder(self, preorder):
        i = 0
        def build(limit):
            nonlocal i
            if i == len(preorder) or preorder[i] > limit:
                return None
            node = TreeNode(preorder[i])
            i += 1
            node.left = build(node.val)
            node.right = build(limit)
            return node
        return build(float('inf'))
