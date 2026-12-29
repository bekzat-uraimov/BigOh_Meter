class Solution:
    def postorderTraversal(self, root):
        out, st = [], [root]
        while st:
            node = st.pop()
            if node:
                out.append(node.val)
                st.append(node.left)
                st.append(node.right)
        return out[::-1]
