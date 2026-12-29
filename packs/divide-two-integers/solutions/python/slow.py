class Solution:
    def divide(self, dividend, divisor):
        neg = (dividend < 0) != (divisor < 0)
        a, b, q = abs(dividend), abs(divisor), 0
        while a >= b:
            a -= b
            q += 1
        q = -q if neg else q
        return max(-2**31, min(2**31 - 1, q))
