class MyHashSet:
    def __init__(self):
        self.b = [[] for _ in range(2069)]

    def add(self, key):
        b = self.b[key % 2069]
        if key not in b:
            b.append(key)

    def remove(self, key):
        b = self.b[key % 2069]
        if key in b:
            b.remove(key)

    def contains(self, key):
        return key in self.b[key % 2069]
