class Solution:
    def deleteDuplicates(self, head):
        dummy = prev = ListNode(0, head)
        while head:
            if head.next and head.next.val == head.val:
                v = head.val
                while head and head.val == v:
                    head = head.next
                prev.next = head
            else:
                prev, head = head, head.next
        return dummy.next
