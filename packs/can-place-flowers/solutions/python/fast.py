class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        prev = 0
        for i, x in enumerate(flowerbed):
            nxt = flowerbed[i + 1] if i + 1 < len(flowerbed) else 0
            if x == prev == nxt == 0:
                n -= 1
                x = 1
            prev = x
        return n <= 0
