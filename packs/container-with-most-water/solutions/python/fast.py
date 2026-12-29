class Solution:
    def maxArea(self, height):
        l, r, best = 0, len(height) - 1, 0
        while l < r:
            if height[l] < height[r]:
                best = max(best, height[l] * (r - l))
                l += 1
            else:
                best = max(best, height[r] * (r - l))
                r -= 1
        return best
