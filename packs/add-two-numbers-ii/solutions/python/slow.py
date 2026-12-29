class Solution:
    def addTwoNumbers(self, l1, l2):
        def size(x):
            n = 0
            while x:
                n, x = n + 1, x.next
            return n
        def at(x, i):
            for _ in range(i):
                x = x.next
            return x.val
        m, n, carry, head = size(l1), size(l2), 0, None
        for k in range(1, max(m, n) + 1):
            carry += (at(l1, m - k) if k <= m else 0) + (at(l2, n - k) if k <= n else 0)
            head = ListNode(carry % 10, head)
            carry //= 10
        return ListNode(1, head) if carry else head
