class Solution:
    def addTwoNumbers(self, l1, l2):
        def size(node):
            count = 0
            while node:
                count += 1
                node = node.next
            return count

        def digit(node, i):
            while node and i:
                node = node.next
                i -= 1
            return node.val if node else 0

        dummy = tail = ListNode()
        carry = 0
        for i in range(max(size(l1), size(l2))):
            carry += digit(l1, i) + digit(l2, i)
            tail.next = ListNode(carry % 10)
            tail = tail.next
            carry //= 10
        if carry:
            tail.next = ListNode(carry)
        return dummy.next
