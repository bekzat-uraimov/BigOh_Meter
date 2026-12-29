class Solution:
    def rotateString(self, s, goal):
        n = len(s)
        if n != len(goal):
            return False
        for k in range(n):
            i = 0
            while i < n and s[(i + k) % n] == goal[i]:
                i += 1
            if i == n:
                return True
        return False
