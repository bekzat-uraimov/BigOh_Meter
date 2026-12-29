class Solution:
    def divide(self, dividend, divisor):
        neg = (dividend < 0) != (divisor < 0)
        a, b, q = abs(dividend), abs(divisor), 0
        for i in range(31, -1, -1):
            if a >> i >= b:
                a -= b << i
                q += 1 << i
        q = -q if neg else q
        return max(-2**31, min(2**31 - 1, q))
