class Solution:
    def searchBST(self, root, val):
        if not root or root.val == val:
            return root
        return self.searchBST(root.left, val) or self.searchBST(root.right, val)
