class Solution:
    def inorderTraversal(self, root):
        out, st = [], []
        while st or root:
            while root:
                st.append(root)
                root = root.left
            root = st.pop()
            out.append(root.val)
            root = root.right
        return out
