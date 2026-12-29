class Codec:
    def serialize(self, root):
        out, st = [], [root]
        while st:
            x = st.pop()
            if x:
                out.append(str(x.val))
                st += [x.right, x.left]
            else:
                out.append('#')
        return ' '.join(out)

    def deserialize(self, data):
        it = iter(data.split())
        def build():
            v = next(it)
            if v == '#':
                return None
            node = TreeNode(int(v))
            node.left = build()
            node.right = build()
            return node
        return build()
