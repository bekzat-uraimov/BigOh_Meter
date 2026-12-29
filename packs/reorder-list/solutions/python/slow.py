class Solution:
    def reorderList(self, head):
        while head and head.next and head.next.next:
            prev = head
            while prev.next.next:
                prev = prev.next
            last, prev.next = prev.next, None
            last.next, head.next = head.next, last
            head = last.next
