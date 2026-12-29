class Solution:
    def relativeSortArray(self, arr1, arr2):
        def key(x):
            return (arr2.index(x), 0) if x in arr2 else (len(arr2), x)
        a = list(arr1)
        for end in range(len(a) - 1, 0, -1):
            for i in range(end):
                if key(a[i]) > key(a[i + 1]):
                    a[i], a[i + 1] = a[i + 1], a[i]
        return a
