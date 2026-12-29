class Solution:
    def deleteNode(self, node):
        while node.next.next:
            node.val = node.next.val
            node = node.next
        node.val, node.next = node.next.val, None
