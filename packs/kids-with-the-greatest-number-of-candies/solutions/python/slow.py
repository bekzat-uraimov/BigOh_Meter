class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        return [all(c + extraCandies >= d for d in candies) for c in candies]
