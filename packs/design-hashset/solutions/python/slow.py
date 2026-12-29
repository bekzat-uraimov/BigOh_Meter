class MyHashSet:
    def __init__(self):
        self.a = []

    def add(self, key):
        self.a = [x for x in self.a if x != key] + [key]

    def remove(self, key):
        self.a = [x for x in self.a if x != key]

    def contains(self, key):
        for x in self.a:
            if x == key:
                return True
        return False
