class Solution:
    def connect(self, root):
        level = root
        while level and level.left:
            node = level
            while node:
                node.left.next = node.right
                if node.next:
                    node.right.next = node.next.left
                node = node.next
            level = level.left
        return root
