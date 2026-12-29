class MyCircularQueue:
    def __init__(self, k):
        self.a, self.k, self.i, self.n = [0] * k, k, 0, 0

    def enQueue(self, value):
        if self.n == self.k:
            return False
        self.a[(self.i + self.n) % self.k] = value
        self.n += 1
        return True

    def deQueue(self):
        if not self.n:
            return False
        self.i = (self.i + 1) % self.k
        self.n -= 1
        return True

    def Front(self):
        return self.a[self.i] if self.n else -1

    def Rear(self):
        return self.a[(self.i + self.n - 1) % self.k] if self.n else -1

    def isEmpty(self):
        return self.n == 0

    def isFull(self):
        return self.n == self.k
