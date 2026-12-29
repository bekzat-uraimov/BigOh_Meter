class Solution:
    def insertionSortList(self, head):
        dummy = prev = ListNode(float('-inf'))
        while head:
            nxt = head.next
            if prev.val > head.val:
                prev = dummy
            while prev.next and prev.next.val < head.val:
                prev = prev.next
            head.next, prev.next = prev.next, head
            prev, head = head, nxt
        return dummy.next
