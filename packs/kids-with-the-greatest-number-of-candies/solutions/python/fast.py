class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        top = max(candies)
        return [c + extraCandies >= top for c in candies]
