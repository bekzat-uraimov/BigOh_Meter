class Solution:
    def swapNodes(self, head, k):
        a = head
        for _ in range(k - 1):
            a = a.next
        b, x = head, a
        while x.next:
            b, x = b.next, x.next
        a.val, b.val = b.val, a.val
        return head
