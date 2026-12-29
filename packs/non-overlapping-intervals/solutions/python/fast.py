class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda p: p[1])
        end, keep = float('-inf'), 0
        for a, b in intervals:
            if a >= end:
                keep += 1
                end = b
        return len(intervals) - keep
