class Solution:
    def buildTree(self, inorder, postorder):
        if not inorder:
            return None
        m = inorder.index(postorder[-1])
        return TreeNode(postorder[-1], self.buildTree(inorder[:m], postorder[:m]),
                        self.buildTree(inorder[m + 1:], postorder[m:-1]))
