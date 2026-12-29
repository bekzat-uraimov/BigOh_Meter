class Solution:
    def convertBST(self, root):
        nodes, st = [], [root]
        while st:
            x = st.pop()
            if x:
                nodes.append(x)
                st += [x.left, x.right]
        vals = [x.val for x in nodes]
        for x in nodes:
            x.val = sum(v for v in vals if v >= x.val)
        return root
