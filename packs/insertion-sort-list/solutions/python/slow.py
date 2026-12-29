class Solution:
    def insertionSortList(self, head):
        swapped = True
        while swapped:
            swapped, x = False, head
            while x.next:
                if x.val > x.next.val:
                    x.val, x.next.val, swapped = x.next.val, x.val, True
                x = x.next
        return head
