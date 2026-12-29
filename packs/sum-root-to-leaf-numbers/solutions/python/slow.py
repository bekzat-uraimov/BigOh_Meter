class Solution:
    def sumNumbers(self, root):
        out = []
        def go(node, s):
            if node:
                s = s + str(node.val)
                if not node.left and not node.right:
                    out.append(s)
                go(node.left, s)
                go(node.right, s)
        go(root, '')
        return sum(int(s) for s in out)
