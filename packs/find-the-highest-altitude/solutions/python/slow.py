class Solution:
    def largestAltitude(self, gain):
        return max(sum(gain[:i]) for i in range(len(gain) + 1))
