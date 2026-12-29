class Solution:
    def customSortString(self, order, s):
        a = list(s)
        for end in range(len(a) - 1, 0, -1):
            for i in range(end):
                if order.find(a[i]) > order.find(a[i + 1]):
                    a[i], a[i + 1] = a[i + 1], a[i]
        return ''.join(a)
