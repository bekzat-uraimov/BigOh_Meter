class Solution:
    def sortList(self, head):
        dummy = ListNode()
        while head:
            prev = dummy
            while prev.next and prev.next.val < head.val:
                prev = prev.next
            prev.next, head.next, head = head, prev.next, head.next
        return dummy.next
