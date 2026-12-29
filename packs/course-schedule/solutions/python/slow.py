class Solution:
    def canFinish(self, numCourses, prerequisites):
        done, changed = [False] * numCourses, True
        while changed:
            changed = False
            blocked = [False] * numCourses
            for a, b in prerequisites:
                if not done[b]:
                    blocked[a] = True
            for i in range(numCourses):
                if not done[i] and not blocked[i]:
                    done[i] = changed = True
        return all(done)
