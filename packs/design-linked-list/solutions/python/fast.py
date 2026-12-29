class MyLinkedList:
    def __init__(self):
        self.n = 0
        self.h, self.t = [0, None, None], [0, None, None]  # value, prev, next
        self.h[2], self.t[1] = self.t, self.h

    def _at(self, i):
        if i < self.n // 2:
            x = self.h[2]
            for _ in range(i):
                x = x[2]
        else:
            x = self.t
            for _ in range(self.n - i):
                x = x[1]
        return x

    def get(self, index):
        return self._at(index)[0] if index < self.n else -1

    def addAtHead(self, val):
        self.addAtIndex(0, val)

    def addAtTail(self, val):
        self.addAtIndex(self.n, val)

    def addAtIndex(self, index, val):
        if index <= self.n:
            nxt = self._at(index)
            x = [val, nxt[1], nxt]
            nxt[1][2] = nxt[1] = x
            self.n += 1

    def deleteAtIndex(self, index):
        if index < self.n:
            x = self._at(index)
            x[1][2], x[2][1] = x[2], x[1]
            self.n -= 1
