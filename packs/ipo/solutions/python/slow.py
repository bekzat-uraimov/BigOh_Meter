class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):
        used = [False] * len(profits)
        for _ in range(k):
            best = -1
            for i in range(len(profits)):
                if not used[i] and capital[i] <= w and (best < 0 or profits[i] > profits[best]):
                    best = i
            if best < 0:
                break
            used[best] = True
            w += profits[best]
        return w
