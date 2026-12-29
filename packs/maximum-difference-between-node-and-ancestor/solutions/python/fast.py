class Solution:
    def maxAncestorDiff(self, root):
        best, st = 0, [(root, root.val, root.val)]
        while st:
            x, lo, hi = st.pop()
            lo, hi = min(lo, x.val), max(hi, x.val)
            best = max(best, hi - lo)
            for c in (x.left, x.right):
                if c:
                    st.append((c, lo, hi))
        return best
