class MyLinkedList:
    def __init__(self):
        self.h = [0, None]

    def _before(self, i):
        x = self.h
        for _ in range(i):
            if x is None:
                return None
            x = x[1]
        return x

    def _size(self):
        n, x = 0, self.h[1]
        while x:
            n, x = n + 1, x[1]
        return n

    def get(self, index):
        x = self._before(index)
        return x[1][0] if x and x[1] else -1

    def addAtHead(self, val):
        self.addAtIndex(0, val)

    def addAtTail(self, val):
        self.addAtIndex(self._size(), val)

    def addAtIndex(self, index, val):
        x = self._before(index)
        if x:
            x[1] = [val, x[1]]

    def deleteAtIndex(self, index):
        x = self._before(index)
        if x and x[1]:
            x[1] = x[1][1]
