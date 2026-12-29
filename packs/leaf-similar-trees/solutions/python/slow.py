class Solution:
    def leafSimilar(self, root1, root2):
        def leaves(x):
            if not x:
                return []
            return leaves(x.left) + leaves(x.right) or [x.val]
        return leaves(root1) == leaves(root2)
