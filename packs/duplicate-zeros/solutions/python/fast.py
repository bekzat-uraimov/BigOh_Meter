class Solution:
    def duplicateZeros(self, arr):
        n = len(arr)
        j = n + arr.count(0)
        for i in range(n - 1, -1, -1):
            j -= 1
            if j < n:
                arr[j] = arr[i]
            if arr[i] == 0:
                j -= 1
                if j < n:
                    arr[j] = 0
