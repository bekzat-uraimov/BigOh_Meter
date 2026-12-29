class Solution:
    def rangeSumBST(self, root, low, high):
        total, st = 0, [root]
        while st:
            x = st.pop()
            if x:
                if x.val < low:
                    st.append(x.right)
                elif x.val > high:
                    st.append(x.left)
                else:
                    total += x.val
                    st += [x.left, x.right]
        return total
