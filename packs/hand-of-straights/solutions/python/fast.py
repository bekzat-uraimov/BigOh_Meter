class Solution:
    def isNStraightHand(self, hand, groupSize):
        if len(hand) % groupSize:
            return False
        c = Counter(hand)
        for x in sorted(c):
            k = c[x]
            if k:
                for y in range(x, x + groupSize):
                    if c[y] < k:
                        return False
                    c[y] -= k
        return True
