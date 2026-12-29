class Solution:
    def detectCycle(self, head):
        seen = []
        while head:
            for x in seen:
                if x is head:
                    return x
            seen.append(head)
            head = head.next
        return None
