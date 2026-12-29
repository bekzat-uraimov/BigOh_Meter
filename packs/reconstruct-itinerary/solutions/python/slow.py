class Solution:
    def findItinerary(self, tickets):
        t = sorted(tickets)
        used, path = [False] * len(t), ['JFK']
        def go():
            if len(path) == len(t) + 1:
                return True
            for i, (a, b) in enumerate(t):
                if not used[i] and a == path[-1]:
                    used[i] = True
                    path.append(b)
                    if go():
                        return True
                    path.pop()
                    used[i] = False
            return False
        go()
        return path
