class Solution:
    def reorderList(self, head):
        slow = fast = head
        while fast.next and fast.next.next:
            slow, fast = slow.next, fast.next.next
        cur, slow.next, prev = slow.next, None, None
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        while prev:
            head.next, prev.next, head, prev = prev, head.next, head.next, prev.next
