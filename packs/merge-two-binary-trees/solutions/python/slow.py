class Solution:
    def mergeTrees(self, root1, root2):
        total = {}
        def add(node, path):
            if node:
                total[path] = total.get(path, 0) + node.val
                add(node.left, path + 'L')
                add(node.right, path + 'R')
        add(root1, '')
        add(root2, '')
        def build(path):
            if path not in total:
                return None
            return TreeNode(total[path], build(path + 'L'), build(path + 'R'))
        return build('')
