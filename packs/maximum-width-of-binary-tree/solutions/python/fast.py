class Solution:
    def widthOfBinaryTree(self, root):
        best, level = 0, [(root, 0)]
        while level:
            first = level[0][1]
            best = max(best, level[-1][1] - first + 1)
            level = [(c, 2 * (i - first) + k) for x, i in level for k, c in enumerate((x.left, x.right)) if c]
        return best
