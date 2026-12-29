class Solution:
    def deleteMiddle(self, head):
        def at(k):
            x = head
            for _ in range(k):
                x = x.next
            return x
        n, x = 0, head
        while x:
            n, x = n + 1, x.next
        if n == 1:
            return None
        for i in range(n // 2, n - 1):
            at(i).val = at(i + 1).val
        at(n - 2).next = None
        return head
