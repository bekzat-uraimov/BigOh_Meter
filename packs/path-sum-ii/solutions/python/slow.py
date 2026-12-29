class Solution:
    def pathSum(self, root, targetSum):
        paths = []
        def go(node, path):
            if node:
                path = path + [node.val]
                if not node.left and not node.right:
                    paths.append(path)
                go(node.left, path)
                go(node.right, path)
        go(root, [])
        return [p for p in paths if sum(p) == targetSum]
