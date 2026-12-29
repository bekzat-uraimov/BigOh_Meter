class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0, list1)
        while list2:
            node, list2 = list2, list2.next
            spot = dummy
            while spot.next and spot.next.val <= node.val:
                spot = spot.next
            node.next = spot.next
            spot.next = node
        return dummy.next
