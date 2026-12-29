class Solution:
    def firstBadVersion(self, n):
        v = 1
        while not isBadVersion(v):
            v += 1
        return v
