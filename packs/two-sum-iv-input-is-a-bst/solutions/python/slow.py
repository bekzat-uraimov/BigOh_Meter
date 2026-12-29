class Solution:
    def findTarget(self, root, k):
        vals, st = [], [root]
        while st:
            x = st.pop()
            if x:
                vals.append(x.val)
                st += [x.left, x.right]
        return any(vals[i] + vals[j] == k for i in range(len(vals)) for j in range(i))
