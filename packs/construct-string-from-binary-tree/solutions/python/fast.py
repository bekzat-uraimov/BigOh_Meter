class Solution:
    def tree2str(self, root):
        out = []
        def go(x):
            out.append(str(x.val))
            if x.left or x.right:
                out.append('(')
                if x.left:
                    go(x.left)
                out.append(')')
            if x.right:
                out.append('(')
                go(x.right)
                out.append(')')
        go(root)
        return ''.join(out)
