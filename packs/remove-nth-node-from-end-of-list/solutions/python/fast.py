class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        lead = lag = dummy
        for _ in range(n):
            lead = lead.next
        while lead.next:
            lead, lag = lead.next, lag.next
        lag.next = lag.next.next
        return dummy.next
