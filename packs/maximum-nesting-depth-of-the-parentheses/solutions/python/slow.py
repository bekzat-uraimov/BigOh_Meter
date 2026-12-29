class Solution:
    def maxDepth(self, s):
        return max(s[:i].count('(') - s[:i].count(')') for i in range(len(s) + 1))
