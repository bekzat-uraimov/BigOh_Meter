class Solution:
    def replaceElements(self, arr):
        return [max(arr[i + 1:], default=-1) for i in range(len(arr))]
