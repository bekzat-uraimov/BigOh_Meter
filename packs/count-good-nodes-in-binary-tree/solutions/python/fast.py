class Solution:
    def goodNodes(self, root):
        st, c = [(root, root.val)], 0
        while st:
            x, top = st.pop()
            if x.val >= top:
                c, top = c + 1, x.val
            for y in (x.left, x.right):
                if y:
                    st.append((y, top))
        return c
