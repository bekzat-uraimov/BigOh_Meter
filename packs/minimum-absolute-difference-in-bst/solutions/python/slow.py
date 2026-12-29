class Solution:
    def getMinimumDifference(self, root):
        vals, st = [], [root]
        while st:
            node = st.pop()
            if node:
                vals.append(node.val)
                st += [node.left, node.right]
        best = float('inf')
        for i in range(len(vals)):
            for j in range(i):
                best = min(best, abs(vals[i] - vals[j]))
        return best
