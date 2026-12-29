class Solution:
    def oddEvenList(self, head):
        n, node = 0, head
        while node:
            n += 1
            node = node.next
        for k in range(1, (n + 1) // 2):
            put = head
            for _ in range(k - 1):
                put = put.next
            prev = put
            for _ in range(k):
                prev = prev.next
            move = prev.next
            prev.next = move.next
            move.next, put.next = put.next, move
        return head
