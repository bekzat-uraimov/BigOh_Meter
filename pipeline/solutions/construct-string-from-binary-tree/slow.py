class Solution:
    def tree2str(self, root):
        def build(node):
            if not node:
                return []
            a, b = build(node.left), build(node.right)
            out = [str(node.val)]
            if a or b:
                out.append('(')
                for piece in a:
                    out.append(piece)
                out.append(')')
            if b:
                out.append('(')
                for piece in b:
                    out.append(piece)
                out.append(')')
            return out
        return ''.join(build(root))
