class Solution:
    def flatten(self, head):
        x = head
        while x:
            if x.child:
                tail = x.child
                while tail.next:
                    tail = tail.next
                tail.next = x.next
                if x.next:
                    x.next.prev = tail
                x.next, x.child.prev, x.child = x.child, x, None
            x = x.next
        return head
