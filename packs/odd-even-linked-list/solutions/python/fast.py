class Solution:
    def oddEvenList(self, head):
        if not head:
            return head
        odd, even = head, head.next
        first = even
        while even and even.next:
            odd.next = odd = even.next
            even.next = even = odd.next
        odd.next = first
        return head
