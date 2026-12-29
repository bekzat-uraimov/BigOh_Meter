class Solution:
    def partition(self, head, x):
        a = small = ListNode()
        b = big = ListNode()
        while head:
            if head.val < x:
                small.next = small = head
            else:
                big.next = big = head
            head = head.next
        big.next = None
        small.next = b.next
        return a.next
