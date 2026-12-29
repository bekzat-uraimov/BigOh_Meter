class Solution:
    def removeElements(self, head, val):
        dummy = ListNode(0, head)
        while True:
            prev = dummy
            while prev.next and prev.next.val != val:
                prev = prev.next
            if not prev.next:
                return dummy.next
            prev.next = prev.next.next
