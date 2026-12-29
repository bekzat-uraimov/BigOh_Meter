class RecentCounter:
    def __init__(self):
        self.a = []

    def ping(self, t):
        self.a.append(t)
        return sum(1 for x in self.a if x >= t - 3000)
