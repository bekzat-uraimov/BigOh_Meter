class Solution:
    def swapNodes(self, head, k):
        a = head
        for _ in range(k - 1):
            a = a.next
        b = head
        while True:
            c, x = 0, b
            while x:
                c, x = c + 1, x.next
            if c == k:
                break
            b = b.next
        a.val, b.val = b.val, a.val
        return head
