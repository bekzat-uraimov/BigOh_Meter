class Solution:
    def binaryTreePaths(self, root):
        out, path = [], []
        def go(node):
            path.append(str(node.val))
            if not node.left and not node.right:
                out.append('->'.join(path))
            if node.left:
                go(node.left)
            if node.right:
                go(node.right)
            path.pop()
        go(root)
        return out
