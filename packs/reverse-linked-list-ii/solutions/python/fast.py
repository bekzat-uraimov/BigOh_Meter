class Solution:
    def reverseBetween(self, head, left, right):
        dummy = prev = ListNode(0, head)
        for _ in range(left - 1):
            prev = prev.next
        cur = prev.next
        for _ in range(right - left):
            move = cur.next
            cur.next = move.next
            move.next = prev.next
            prev.next = move
        return dummy.next
