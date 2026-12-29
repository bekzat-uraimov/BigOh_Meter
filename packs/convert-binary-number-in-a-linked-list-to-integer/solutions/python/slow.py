class Solution:
    def getDecimalValue(self, head):
        x = 0
        while head:
            p, node = 1, head.next
            while node:
                p *= 2
                node = node.next
            x += head.val * p
            head = head.next
        return x
