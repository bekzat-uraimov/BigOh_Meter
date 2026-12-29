class Solution:
    def totalFruit(self, fruits):
        cnt, l = defaultdict(int), 0
        for x in fruits:
            cnt[x] += 1
            if len(cnt) > 2:
                y = fruits[l]
                cnt[y] -= 1
                if not cnt[y]:
                    del cnt[y]
                l += 1
        return len(fruits) - l
