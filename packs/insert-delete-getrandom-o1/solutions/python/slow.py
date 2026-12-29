class RandomizedSet:
    def __init__(self):
        self.a = []

    def insert(self, val):
        if val in self.a:
            return False
        self.a.append(val)
        return True

    def remove(self, val):
        if val not in self.a:
            return False
        self.a.remove(val)
        return True

    def getRandom(self):
        return random.choice(self.a)
