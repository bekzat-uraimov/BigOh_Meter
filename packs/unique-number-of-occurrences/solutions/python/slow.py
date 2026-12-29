class Solution:
    def uniqueOccurrences(self, arr):
        counts = {}
        for x in arr:
            times = 0
            for y in arr:
                if y == x:
                    times += 1
            counts[x] = times
        return len(set(counts.values())) == len(counts)
