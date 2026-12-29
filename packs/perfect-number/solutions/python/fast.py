class Solution:
    def checkPerfectNumber(self, num):
        if num < 2:
            return False
        s = 1
        for i in range(2, math.isqrt(num) + 1):
            if num % i == 0:
                s += i + (num // i if i * i != num else 0)
        return s == num
