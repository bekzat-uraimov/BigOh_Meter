class NestedIterator:
    def __init__(self, nestedList):
        self.items = nestedList
        self.at = 0

    def find(self, place):
        """Walk from the start to the integer at this place."""
        st = self.items[::-1]
        while st:
            x = st.pop()
            if not x.isInteger():
                st += x.getList()[::-1]
            elif place == 0:
                return x
            else:
                place -= 1
        return None

    def next(self):
        self.at += 1
        return self.find(self.at - 1).getInteger()

    def hasNext(self):
        return self.find(self.at) is not None
