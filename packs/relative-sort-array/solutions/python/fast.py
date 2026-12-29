class Solution:
    def relativeSortArray(self, arr1, arr2):
        c, out = Counter(arr1), []
        for x in arr2:
            out += [x] * c.pop(x)
        for x in sorted(c):
            out += [x] * c[x]
        return out
