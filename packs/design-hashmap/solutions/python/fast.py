class MyHashMap:
    def __init__(self):
        self.b = [[] for _ in range(2069)]

    def put(self, key, value):
        b = self.b[key % 2069]
        for p in b:
            if p[0] == key:
                p[1] = value
                return
        b.append([key, value])

    def get(self, key):
        for k, v in self.b[key % 2069]:
            if k == key:
                return v
        return -1

    def remove(self, key):
        i = key % 2069
        self.b[i] = [p for p in self.b[i] if p[0] != key]
