class Solution:
    def largestValues(self, root):
        out, st = [], [(root, 0)] if root else []
        while st:
            x, d = st.pop()
            if d == len(out):
                out.append(x.val)
            elif x.val > out[d]:
                out[d] = x.val
            for c in (x.left, x.right):
                if c:
                    st.append((c, d + 1))
        return out
