class Solution:
    def jobScheduling(self, startTime, endTime, profit):
        ends, best = [0], [0]
        for e, s, p in sorted(zip(endTime, startTime, profit)):
            v = best[bisect.bisect_right(ends, s) - 1] + p
            if v > best[-1]:
                ends.append(e)
                best.append(v)
        return best[-1]
