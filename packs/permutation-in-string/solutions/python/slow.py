class Solution:
    def checkInclusion(self, s1, s2):
        key, k = sorted(s1), len(s1)
        return any(sorted(s2[i:i + k]) == key for i in range(len(s2) - k + 1))
