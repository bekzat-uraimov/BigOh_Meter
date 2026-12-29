class Solution:
    def preorder(self, root):
        out, st = [], [root] if root else []
        while st:
            x = st.pop()
            out.append(x.val)
            st.extend(reversed(x.children))
        return out
