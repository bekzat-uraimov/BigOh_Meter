class Solution:
    def reverseKGroup(self, head, k):
        dummy = prev = ListNode(0, head)
        while True:
            end = prev
            for _ in range(k):
                end = end.next
                if not end:
                    return dummy.next
            start, after = prev.next, end.next
            p, cur = after, start
            while cur is not after:
                cur.next, p, cur = p, cur, cur.next
            prev.next = end
            prev = start
