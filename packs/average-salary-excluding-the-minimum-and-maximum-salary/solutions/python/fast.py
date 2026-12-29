class Solution:
    def average(self, salary):
        s, lo, hi = 0, salary[0], salary[0]
        for x in salary:
            s += x
            if x < lo:
                lo = x
            elif x > hi:
                hi = x
        return (s - lo - hi) / (len(salary) - 2)
