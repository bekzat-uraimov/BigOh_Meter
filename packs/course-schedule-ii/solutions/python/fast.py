class Solution:
    def findOrder(self, numCourses, prerequisites):
        adj, deg = [[] for _ in range(numCourses)], [0] * numCourses
        for a, b in prerequisites:
            adj[b].append(a)
            deg[a] += 1
        ready = [i for i in range(numCourses) if deg[i] == 0]
        for x in ready:
            for y in adj[x]:
                deg[y] -= 1
                if deg[y] == 0:
                    ready.append(y)
        return ready if len(ready) == numCourses else []
