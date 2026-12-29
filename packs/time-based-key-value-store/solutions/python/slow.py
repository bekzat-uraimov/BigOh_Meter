class TimeMap:
    def __init__(self):
        self.a = []

    def set(self, key, value, timestamp):
        self.a.append((key, value, timestamp))

    def get(self, key, timestamp):
        best, res = 0, ''
        for k, v, t in self.a:
            if k == key and best <= t <= timestamp:
                best, res = t, v
        return res
