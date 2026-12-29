class Solution:
    def findOrder(self, numCourses, prerequisites):
        done, order = [False] * numCourses, []
        while len(order) < numCourses:
            blocked = [False] * numCourses
            for a, b in prerequisites:
                if not done[b]:
                    blocked[a] = True
            new = [i for i in range(numCourses) if not done[i] and not blocked[i]]
            if not new:
                return []
            for i in new:
                done[i] = True
            order += new
        return order
