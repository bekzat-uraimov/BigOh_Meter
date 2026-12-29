class Solution:
    def eventualSafeNodes(self, graph):
        safe, changed = [False] * len(graph), True
        while changed:
            changed = False
            for i in range(len(graph)):
                if not safe[i] and all(safe[j] for j in graph[i]):
                    safe[i] = changed = True
        return [i for i, s in enumerate(safe) if s]
