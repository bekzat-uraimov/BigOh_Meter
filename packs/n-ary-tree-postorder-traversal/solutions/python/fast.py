class Solution:
    def postorder(self, root):
        out, st = [], [root] if root else []
        while st:
            x = st.pop()
            out.append(x.val)
            st.extend(x.children)
        return out[::-1]
