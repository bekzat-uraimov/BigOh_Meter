class Solution:
    def insert(self, intervals, newInterval):
        out, i, n = [], 0, len(intervals)
        a, b = newInterval
        while i < n and intervals[i][1] < a:
            out.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= b:
            a, b = min(a, intervals[i][0]), max(b, intervals[i][1])
            i += 1
        out.append([a, b])
        out.extend(intervals[i:])
        return out
