class Solution:
    def replaceElements(self, arr):
        top = -1
        for i in range(len(arr) - 1, -1, -1):
            x = arr[i]
            arr[i] = top
            if x > top:
                top = x
        return arr
