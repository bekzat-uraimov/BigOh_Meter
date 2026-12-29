class Solution:
    def numRescueBoats(self, people, limit):
        a, c = list(people), 0
        while a:
            x = max(a)
            a.remove(x)
            ok = [y for y in a if x + y <= limit]
            if ok:
                a.remove(max(ok))
            c += 1
        return c
