class MyQueue:
    def __init__(self):
        self.a = []

    def push(self, x):
        b = []
        while self.a:
            b.append(self.a.pop())
        self.a.append(x)
        while b:
            self.a.append(b.pop())

    def pop(self):
        return self.a.pop()

    def peek(self):
        return self.a[-1]

    def empty(self):
        return len(self.a) == 0
