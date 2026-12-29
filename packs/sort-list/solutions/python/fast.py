class Solution:
    def sortList(self, head):
        n, node = 0, head
        while node:
            n += 1
            node = node.next
        dummy = ListNode(0, head)
        size = 1
        while size < n:
            tail, cur = dummy, dummy.next
            while cur:
                a = cur
                for _ in range(size - 1):
                    if not cur:
                        break
                    cur = cur.next
                b = cur.next if cur else None
                if cur:
                    cur.next = None
                cur = b
                for _ in range(size - 1):
                    if not cur:
                        break
                    cur = cur.next
                rest = cur.next if cur else None
                if cur:
                    cur.next = None
                while a and b:
                    if a.val <= b.val:
                        tail.next, a = a, a.next
                    else:
                        tail.next, b = b, b.next
                    tail = tail.next
                tail.next = a or b
                while tail.next:
                    tail = tail.next
                cur = rest
            size *= 2
        return dummy.next
