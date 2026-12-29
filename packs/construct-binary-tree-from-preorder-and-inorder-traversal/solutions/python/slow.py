class Solution:
    def buildTree(self, preorder, inorder):
        if not preorder:
            return None
        m = inorder.index(preorder[0])
        return TreeNode(preorder[0], self.buildTree(preorder[1:m + 1], inorder[:m]),
                        self.buildTree(preorder[m + 1:], inorder[m + 1:]))
