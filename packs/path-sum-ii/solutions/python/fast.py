class Solution:
    def pathSum(self, root, targetSum):
        out, path = [], []
        def go(node, left):
            if not node:
                return
            path.append(node.val)
            left -= node.val
            if left == 0 and not node.left and not node.right:
                out.append(path[:])
            go(node.left, left)
            go(node.right, left)
            path.pop()
        go(root, targetSum)
        return out
