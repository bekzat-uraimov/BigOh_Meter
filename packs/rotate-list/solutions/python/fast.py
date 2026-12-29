class Solution:
    def rotateRight(self, head, k):
        if not head:
            return head
        n, tail = 1, head
        while tail.next:
            tail = tail.next
            n += 1
        tail.next = head
        for _ in range(n - k % n):
            tail = tail.next
        head, tail.next = tail.next, None
        return head
