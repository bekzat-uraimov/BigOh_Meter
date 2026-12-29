class BSTIterator:
    def __init__(self, root):
        self.root = root
        self.last = float('-inf')

    def _find(self):
        best, st = None, [self.root]
        while st:
            node = st.pop()
            if node:
                if node.val > self.last and (best is None or node.val < best):
                    best = node.val
                st += [node.left, node.right]
        return best

    def next(self):
        self.last = self._find()
        return self.last

    def hasNext(self):
        return self._find() is not None
