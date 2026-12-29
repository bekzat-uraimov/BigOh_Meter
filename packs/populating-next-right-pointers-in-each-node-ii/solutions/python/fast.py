class Solution:
    def connect(self, root):
        level = root
        while level:
            dummy = tail = Node(0)
            while level:
                for child in (level.left, level.right):
                    if child:
                        tail.next = child
                        tail = child
                level = level.next
            level = dummy.next
        return root
