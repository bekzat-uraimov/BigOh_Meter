class Solution:
    def isUgly(self, n):
        if n < 1:
            return False
        d, primes = 2, []
        while d * d <= n:
            if n % d == 0:
                primes.append(d)
                n //= d
            else:
                d += 1
        if n > 1:
            primes.append(n)
        return all(p in (2, 3, 5) for p in primes)
