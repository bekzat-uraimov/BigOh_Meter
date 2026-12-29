class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        self.head, self.tail = [None] * 4, [None] * 4  # node = [prev, next, key, value]
        self.head[1], self.tail[0] = self.tail, self.head

    def _unlink(self, node):
        node[0][1], node[1][0] = node[1], node[0]

    def _append(self, node):
        last = self.tail[0]
        last[1] = self.tail[0] = node
        node[0], node[1] = last, self.tail

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self._unlink(node)
        self._append(node)
        return node[3]

    def put(self, key, value):
        if key in self.map:
            self._unlink(self.map[key])
        node = self.map[key] = [None, None, key, value]
        self._append(node)
        if len(self.map) > self.cap:
            old = self.head[1]
            self._unlink(old)
            del self.map[old[2]]
