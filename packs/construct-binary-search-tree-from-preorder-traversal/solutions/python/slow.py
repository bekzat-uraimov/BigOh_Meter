class Solution:
    def bstFromPreorder(self, preorder):
        if not preorder:
            return None
        x = preorder[0]
        return TreeNode(x, self.bstFromPreorder([v for v in preorder if v < x]), self.bstFromPreorder([v for v in preorder if v > x]))
