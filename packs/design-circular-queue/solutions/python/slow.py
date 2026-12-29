class MyCircularQueue:
    def __init__(self, k):
        self.a, self.k = [], k

    def enQueue(self, value):
        if len(self.a) == self.k:
            return False
        copy = []
        for x in self.a:
            copy.append(x)
        copy.append(value)
        self.a = copy
        return True

    def deQueue(self):
        if not self.a:
            return False
        copy = []
        for i in range(1, len(self.a)):
            copy.append(self.a[i])
        self.a = copy
        return True

    def Front(self):
        return self.a[0] if self.a else -1

    def Rear(self):
        return self.a[-1] if self.a else -1

    def isEmpty(self):
        return len(self.a) == 0

    def isFull(self):
        return len(self.a) == self.k
