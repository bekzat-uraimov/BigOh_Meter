class Solution:
    def pairSum(self, head):
        n, x = 0, head
        while x:
            n, x = n + 1, x.next
        best, a = 0, head
        for i in range(n // 2):
            b = head
            for _ in range(n - 1 - i):
                b = b.next
            best = max(best, a.val + b.val)
            a = a.next
        return best
