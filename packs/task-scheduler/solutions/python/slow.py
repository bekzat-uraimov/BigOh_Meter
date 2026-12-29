class Solution:
    def leastInterval(self, tasks, n):
        left, ready, t = Counter(tasks), defaultdict(int), 0
        while left:
            can = sorted((x for x in left if ready[x] <= t), key=lambda x: (-left[x], x))
            if can:
                x = can[0]
                left[x] -= 1
                ready[x] = t + n + 1
                if not left[x]:
                    del left[x]
            t += 1
        return t
