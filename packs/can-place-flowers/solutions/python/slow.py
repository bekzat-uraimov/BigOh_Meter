class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        m = len(flowerbed)
        for _ in range(n):
            for i in range(m):
                if not any(flowerbed[max(0, i - 1):i + 2]):
                    flowerbed[i] = 1
                    break
            else:
                return False
        return True
