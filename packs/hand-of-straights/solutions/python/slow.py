class Solution:
    def isNStraightHand(self, hand, groupSize):
        a = list(hand)
        while a:
            x = min(a)
            for y in range(x, x + groupSize):
                if y not in a:
                    return False
                a.remove(y)
        return True
