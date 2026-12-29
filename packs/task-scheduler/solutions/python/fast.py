class Solution:
    def leastInterval(self, tasks, n):
        c = Counter(tasks).values()
        top = max(c)
        return max(len(tasks), (top - 1) * (n + 1) + sum(x == top for x in c))
