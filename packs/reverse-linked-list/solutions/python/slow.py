class Solution:
    def reverseList(self, head):
        vals = []
        while head:
            vals = [head.val] + vals
            head = head.next
        dummy = tail = ListNode()
        for v in vals:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next
