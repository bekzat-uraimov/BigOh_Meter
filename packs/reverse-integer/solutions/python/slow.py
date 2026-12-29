class Solution:
    def reverse(self, x):
        digits, y = [], abs(x)
        while y:
            digits.insert(0, y % 10)
            y //= 10
        r = 0
        for i in range(len(digits)):
            p = 1
            for _ in range(i):
                p *= 10
            r += digits[i] * p
        r = -r if x < 0 else r
        return r if -2**31 <= r < 2**31 else 0
