class Solution:
    def equalPairs(self, grid):
        rows = Counter(map(tuple, grid))
        return sum(rows[c] for c in zip(*grid))
