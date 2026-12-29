class Solution:
    def convertBST(self, root):
        s, st, x = 0, [], root
        while st or x:
            while x:
                st.append(x)
                x = x.right
            x = st.pop()
            s += x.val
            x.val = s
            x = x.left
        return root
