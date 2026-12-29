class RandomizedSet:
    def __init__(self):
        self.a = []
        self.pos = {}

    def insert(self, val):
        if val in self.pos:
            return False
        self.pos[val] = len(self.a)
        self.a.append(val)
        return True

    def remove(self, val):
        if val not in self.pos:
            return False
        i, last = self.pos.pop(val), self.a.pop()
        if last != val:
            self.a[i] = last
            self.pos[last] = i
        return True

    def getRandom(self):
        return random.choice(self.a)
