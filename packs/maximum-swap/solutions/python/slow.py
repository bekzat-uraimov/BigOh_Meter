class Solution:
    def maximumSwap(self, num):
        a, best = list(str(num)), num
        for i in range(len(a)):
            for j in range(i):
                b = a[:]
                b[i], b[j] = b[j], b[i]
                best = max(best, int(''.join(b)))
        return best
