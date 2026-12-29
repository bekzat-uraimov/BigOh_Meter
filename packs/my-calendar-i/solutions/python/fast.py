class MyCalendar:
    def __init__(self):
        self.s, self.e = [], []

    def book(self, startTime, endTime):
        i = bisect.bisect_left(self.s, startTime)
        if (i and self.e[i - 1] > startTime) or (i < len(self.s) and self.s[i] < endTime):
            return False
        self.s.insert(i, startTime)
        self.e.insert(i, endTime)
        return True
