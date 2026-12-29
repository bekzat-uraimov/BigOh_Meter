class Solution:
    def partition(self, head, x):
        changed = True
        while changed:
            changed = False
            node = head
            while node and node.next:
                if node.val >= x and node.next.val < x:
                    node.val, node.next.val = node.next.val, node.val
                    changed = True
                node = node.next
        return head
