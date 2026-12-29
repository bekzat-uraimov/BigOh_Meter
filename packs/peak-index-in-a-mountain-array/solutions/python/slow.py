class Solution:
    def peakIndexInMountainArray(self, arr):
        i = 0
        while arr[i] < arr[i + 1]:
            i += 1
        return i
