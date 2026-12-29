class Solution:
    def getDecimalValue(self, head):
        x = 0
        while head:
            x = x << 1 | head.val
            head = head.next
        return x
