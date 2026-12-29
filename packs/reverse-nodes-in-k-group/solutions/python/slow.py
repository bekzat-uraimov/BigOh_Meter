class Solution:
    def reverseKGroup(self, head, k):
        vals = []
        while head:
            vals.append(head.val)
            head = head.next
        for i in range(0, len(vals) - k + 1, k):
            vals = vals[:i] + vals[i:i + k][::-1] + vals[i + k:]
        dummy = tail = ListNode()
        for v in vals:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next
