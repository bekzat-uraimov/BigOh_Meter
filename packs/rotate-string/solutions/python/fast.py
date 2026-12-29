class Solution:
    def rotateString(self, s, goal):
        if len(s) != len(goal):
            return False
        fail, k = [0] * len(goal), 0
        for i in range(1, len(goal)):
            while k and goal[i] != goal[k]:
                k = fail[k - 1]
            k += goal[i] == goal[k]
            fail[i] = k
        k = 0
        for ch in s + s:
            while k and (k == len(goal) or ch != goal[k]):
                k = fail[k - 1]
            k += ch == goal[k]
            if k == len(goal):
                return True
        return False
