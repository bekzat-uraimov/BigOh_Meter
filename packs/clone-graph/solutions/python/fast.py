class Solution:
    def cloneGraph(self, node):
        if not node:
            return None
        copy, st = {node: Node(node.val)}, [node]
        while st:
            x = st.pop()
            for y in x.neighbors:
                if y not in copy:
                    copy[y] = Node(y.val)
                    st.append(y)
                copy[x].neighbors.append(copy[y])
        return copy[node]
