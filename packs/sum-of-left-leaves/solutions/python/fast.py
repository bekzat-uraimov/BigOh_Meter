class Solution:
    def sumOfLeftLeaves(self, root):
        total, st = 0, [(root, False)]
        while st:
            x, left = st.pop()
            if left and not x.left and not x.right:
                total += x.val
            if x.left:
                st.append((x.left, True))
            if x.right:
                st.append((x.right, False))
        return total
