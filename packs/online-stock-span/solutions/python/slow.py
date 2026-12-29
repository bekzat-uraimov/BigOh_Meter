class StockSpanner:
    def __init__(self):
        self.a = []

    def next(self, price):
        self.a.append(price)
        i = len(self.a) - 1
        while i >= 0 and self.a[i] <= price:
            i -= 1
        return len(self.a) - 1 - i
