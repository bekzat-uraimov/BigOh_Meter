class TimeMap:
    def __init__(self):
        self.t, self.v = defaultdict(list), defaultdict(list)

    def set(self, key, value, timestamp):
        self.t[key].append(timestamp)
        self.v[key].append(value)

    def get(self, key, timestamp):
        i = bisect.bisect_right(self.t.get(key, []), timestamp)
        return self.v[key][i - 1] if i else ''
