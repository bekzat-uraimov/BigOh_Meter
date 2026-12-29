class Solution:
    def isBipartite(self, graph):
        color = {}
        for s in range(len(graph)):
            if s not in color:
                color[s], st = 0, [s]
                while st:
                    x = st.pop()
                    for y in graph[x]:
                        if y not in color:
                            color[y] = 1 - color[x]
                            st.append(y)
                        elif color[y] == color[x]:
                            return False
        return True
