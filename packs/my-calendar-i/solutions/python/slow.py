class MyCalendar:
    def __init__(self):
        self.a = []

    def book(self, startTime, endTime):
        for s, e in self.a:
            if startTime < e and s < endTime:
                return False
        self.a.append((startTime, endTime))
        return True
