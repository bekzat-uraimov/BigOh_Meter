class Solution:
    def hasCycle(self, head):
        seen = []
        while head:
            for x in seen:
                if x is head:
                    return True
            seen.append(head)
            head = head.next
        return False
