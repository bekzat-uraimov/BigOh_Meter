class Solution:
    def isSubtree(self, root, subRoot):
        def text(t):
            out, st = [], [t]
            while st:
                x = st.pop()
                if x:
                    out.append(x.val)
                    st += [x.right, x.left]
                else:
                    out.append(None)
            return out
        a, b = text(root), text(subRoot)
        fail, k = [0] * len(b), 0
        for i in range(1, len(b)):
            while k and b[i] != b[k]:
                k = fail[k - 1]
            k += b[i] == b[k]
            fail[i] = k
        k = 0
        for x in a:
            while k and x != b[k]:
                k = fail[k - 1]
            k += x == b[k]
            if k == len(b):
                return True
        return False
