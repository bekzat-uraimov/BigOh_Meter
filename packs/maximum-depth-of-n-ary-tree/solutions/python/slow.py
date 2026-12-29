class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        best, st = 0, [(root, [root.val])]
        while st:
            x, path = st.pop()
            best = max(best, len(path))
            for c in x.children:
                st.append((c, path + [c.val]))
        return best
