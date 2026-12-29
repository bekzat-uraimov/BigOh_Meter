class MinStack:
    def __init__(self):
        self.st = []

    def push(self, val):
        self.st.append(val)

    def pop(self):
        self.st.pop()

    def top(self):
        return self.st[-1]

    def getMin(self):
        return min(self.st)
