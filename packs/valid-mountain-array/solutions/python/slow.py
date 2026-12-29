class Solution:
    def validMountainArray(self, arr):
        n = len(arr)
        for t in range(1, n - 1):
            if all(arr[i] < arr[i + 1] for i in range(t)) and all(arr[i] > arr[i + 1] for i in range(t, n - 1)):
                return True
        return False
