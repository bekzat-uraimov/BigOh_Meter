class Solution:
    def rangeSumBST(self, root, low, high):
        if not root:
            return 0
        here = root.val if low <= root.val <= high else 0
        return here + self.rangeSumBST(root.left, low, high) + self.rangeSumBST(root.right, low, high)
