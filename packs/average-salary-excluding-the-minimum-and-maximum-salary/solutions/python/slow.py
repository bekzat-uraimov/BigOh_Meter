class Solution:
    def average(self, salary):
        keep = [x for x in salary if any(y < x for y in salary) and any(y > x for y in salary)]
        return sum(keep) / len(keep)
