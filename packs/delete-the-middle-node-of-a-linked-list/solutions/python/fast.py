class Solution:
    def deleteMiddle(self, head):
        dummy = slow = ListNode(0, head)
        fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        slow.next = slow.next.next
        return dummy.next
