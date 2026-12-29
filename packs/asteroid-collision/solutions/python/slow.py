class Solution:
    def asteroidCollision(self, asteroids):
        a = list(asteroids)
        while True:
            for i in range(len(a) - 1):
                if a[i] > 0 > a[i + 1]:
                    keep = [a[i]] if a[i] > -a[i + 1] else [a[i + 1]] if a[i] < -a[i + 1] else []
                    a = a[:i] + keep + a[i + 2:]
                    break
            else:
                return a
