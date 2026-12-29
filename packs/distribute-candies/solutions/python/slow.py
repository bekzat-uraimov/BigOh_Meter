class Solution:
    def distributeCandies(self, candyType):
        kinds = []
        for x in candyType:
            if x not in kinds:
                kinds.append(x)
        return min(len(candyType) // 2, len(kinds))
