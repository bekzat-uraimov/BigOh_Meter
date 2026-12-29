class Solution:
    def numSquares(self, n):
        def sq(x):
            return math.isqrt(x) ** 2 == x
        if sq(n):
            return 1
        m = n
        while m % 4 == 0:
            m //= 4
        if m % 8 == 7:
            return 4
        return 2 if any(sq(n - i * i) for i in range(1, math.isqrt(n) + 1)) else 3
