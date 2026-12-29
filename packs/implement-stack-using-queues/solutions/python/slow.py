class MyStack:
    def __init__(self):
        self.q = []

    def push(self, x):
        self.q.append(x)

    def pop(self):
        other = []
        while len(self.q) > 1:
            other.append(self.q.pop(0))
        x = self.q.pop(0)
        self.q = other
        return x

    def top(self):
        x = self.pop()
        self.q.append(x)
        return x

    def empty(self):
        return len(self.q) == 0
