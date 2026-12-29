class Solution:
    def isValidBST(self, root):
        def all_in(node, low, high):
            todo = [node]
            while todo:
                node = todo.pop()
                if node:
                    if not low < node.val < high:
                        return False
                    todo += (node.left, node.right)
            return True

        if not root:
            return True
        return (all_in(root.left, -inf, root.val) and all_in(root.right, root.val, inf)
                and self.isValidBST(root.left) and self.isValidBST(root.right))
