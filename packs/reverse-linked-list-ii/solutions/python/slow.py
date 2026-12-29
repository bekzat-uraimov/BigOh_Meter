class Solution:
    def reverseBetween(self, head, left, right):
        def at(k):
            node = head
            for _ in range(k - 1):
                node = node.next
            return node
        while left < right:
            a, b = at(left), at(right)
            a.val, b.val = b.val, a.val
            left += 1
            right -= 1
        return head
