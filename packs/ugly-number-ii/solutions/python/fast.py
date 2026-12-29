class Solution:
    def nthUglyNumber(self, n):
        a, i, j, k = [1], 0, 0, 0
        while len(a) < n:
            x = min(a[i] * 2, a[j] * 3, a[k] * 5)
            a.append(x)
            i += x == a[i] * 2
            j += x == a[j] * 3
            k += x == a[k] * 5
        return a[-1]
