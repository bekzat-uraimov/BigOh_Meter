class MyHashMap:
    def __init__(self):
        self.a = []

    def put(self, key, value):
        self.remove(key)
        self.a.append((key, value))

    def get(self, key):
        for k, v in self.a:
            if k == key:
                return v
        return -1

    def remove(self, key):
        self.a = [p for p in self.a if p[0] != key]
