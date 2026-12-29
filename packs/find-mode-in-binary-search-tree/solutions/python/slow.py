class Solution:
    def findMode(self, root):
        vals, st = [], [root]
        while st:
            x = st.pop()
            if x:
                vals.append(x.val)
                st += [x.left, x.right]
        top = max(vals.count(v) for v in vals)
        out = []
        for v in vals:
            if v not in out and vals.count(v) == top:
                out.append(v)
        return out
