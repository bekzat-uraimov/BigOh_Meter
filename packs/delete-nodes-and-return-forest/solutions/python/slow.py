class Solution:
    def delNodes(self, root, to_delete):
        roots = [root]
        for v in to_delete:
            st, new = [(r, None, '') for r in roots], []
            while st:
                x, parent, side = st.pop()
                if x.val == v:
                    if parent:
                        setattr(parent, side, None)
                    else:
                        roots = [r for r in roots if r is not x]
                    roots = roots + [c for c in (x.left, x.right) if c]
                    break
                for s in ('left', 'right'):
                    if getattr(x, s):
                        st.append((getattr(x, s), x, s))
        return roots
