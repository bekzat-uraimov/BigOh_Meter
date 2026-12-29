class Solution:
    def isSameTree(self, p, q):
        def text(node):
            if not node:
                return '#'
            return '(' + text(node.left) + str(node.val) + text(node.right) + ')'
        return text(p) == text(q)
