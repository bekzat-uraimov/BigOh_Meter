class Solution:
    def mergeKLists(self, lists):
        dummy = tail = ListNode()
        while True:
            best = -1
            for i in range(len(lists)):
                if lists[i] and (best < 0 or lists[i].val < lists[best].val):
                    best = i
            if best < 0:
                return dummy.next
            tail.next = lists[best]
            tail = tail.next
            lists[best] = lists[best].next
