class Solution:
    def flatten(self, head):
        def nodes(x):
            out = []
            while x:
                out = out + [x] + nodes(x.child)
                x = x.next
            return out
        a = nodes(head)
        for i, x in enumerate(a):
            x.child = None
            x.prev = a[i - 1] if i else None
            x.next = a[i + 1] if i + 1 < len(a) else None
        return head
