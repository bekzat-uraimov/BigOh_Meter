class Solution:
    def preorderTraversal(self, root):
        out, st = [], [root]
        while st:
            node = st.pop()
            if node:
                out.append(node.val)
                st.append(node.right)
                st.append(node.left)
        return out
