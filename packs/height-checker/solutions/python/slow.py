class Solution:
    def heightChecker(self, heights):
        a = list(heights)
        for end in range(len(a) - 1, 0, -1):
            for i in range(end):
                if a[i] > a[i + 1]:
                    a[i], a[i + 1] = a[i + 1], a[i]
        return sum(x != y for x, y in zip(a, heights))
