class Solution:
    def swapPairs(self, head):
        vals = []
        while head:
            vals.append(head.val)
            head = head.next
        for i in range(0, len(vals) - 1, 2):
            vals = vals[:i] + [vals[i + 1], vals[i]] + vals[i + 2:]
        dummy = tail = ListNode()
        for v in vals:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next
