class Solution:
    def threeConsecutiveOdds(self, arr):
        found = False
        for i in range(len(arr) - 2):
            if all(x % 2 == 1 for x in arr[i:i + 3]):
                found = True
        return found
