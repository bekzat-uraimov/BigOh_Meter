class Solution:
    def findKthPositive(self, arr, k):
        x = 0
        while k:
            x += 1
            for y in arr:
                if y == x:
                    break
            else:
                k -= 1
        return x
