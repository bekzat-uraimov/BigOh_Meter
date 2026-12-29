class Solution:
    def deleteDuplicates(self, head):
        kept = []
        while head:
            if head.val not in kept:
                kept.append(head.val)
            head = head.next
        dummy = tail = ListNode()
        for v in kept:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next
