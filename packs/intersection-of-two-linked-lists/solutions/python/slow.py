class Solution:
    def getIntersectionNode(self, headA, headB):
        while headA:
            b = headB
            while b:
                if b is headA:
                    return b
                b = b.next
            headA = headA.next
        return None
