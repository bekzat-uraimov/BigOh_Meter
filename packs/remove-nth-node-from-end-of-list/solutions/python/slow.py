class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = prev = ListNode(0, head)
        while True:
            left, node = 0, prev.next
            while node:
                left += 1
                node = node.next
            if left == n:
                prev.next = prev.next.next
                return dummy.next
            prev = prev.next
