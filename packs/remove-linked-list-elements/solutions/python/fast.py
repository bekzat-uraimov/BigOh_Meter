class Solution:
    def removeElements(self, head, val):
        dummy = prev = ListNode(0, head)
        while prev.next:
            if prev.next.val == val:
                prev.next = prev.next.next
            else:
                prev = prev.next
        return dummy.next
