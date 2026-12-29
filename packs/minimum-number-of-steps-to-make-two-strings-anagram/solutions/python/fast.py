class Solution:
    def minSteps(self, s, t):
        return sum((Counter(s) - Counter(t)).values())
