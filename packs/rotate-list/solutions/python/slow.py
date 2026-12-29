class Solution:
    def rotateRight(self, head, k):
        n, node = 0, head
        while node:
            n += 1
            node = node.next
        if n < 2:
            return head
        for _ in range(k % n):
            prev = head
            while prev.next.next:
                prev = prev.next
            last = prev.next
            prev.next = None
            last.next = head
            head = last
        return head
