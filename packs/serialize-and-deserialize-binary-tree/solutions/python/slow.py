class Codec:
    def serialize(self, root):
        if not root:
            return '#'
        return str(root.val) + ' ' + self.serialize(root.left) + ' ' + self.serialize(root.right)

    def deserialize(self, data):
        def build(items):
            v, items = items[0], items[1:]
            if v == '#':
                return None, items
            node = TreeNode(int(v))
            node.left, items = build(items)
            node.right, items = build(items)
            return node, items
        return build(data.split())[0]
