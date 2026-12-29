class Solution:
    def kthFactor(self, n, k):
        r = math.isqrt(n)
        for i in range(1, r + 1):
            if n % i == 0:
                k -= 1
                if not k:
                    return i
        for i in range(r - (r * r == n), 0, -1):
            if n % i == 0:
                k -= 1
                if not k:
                    return n // i
        return -1
