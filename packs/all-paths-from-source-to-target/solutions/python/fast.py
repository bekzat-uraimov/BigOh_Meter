class Solution:
    def allPathsSourceTarget(self, graph):
        out, path, end = [], [0], len(graph) - 1
        def go(x):
            if x == end:
                out.append(path[:])
                return
            for y in graph[x]:
                path.append(y)
                go(y)
                path.pop()
        go(0)
        return out
