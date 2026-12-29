class Solution:
    def heightChecker(self, heights):
        cnt, c, h = [0] * 101, 0, 0
        for x in heights:
            cnt[x] += 1
        for x in heights:
            while not cnt[h]:
                h += 1
            c += x != h
            cnt[h] -= 1
        return c
