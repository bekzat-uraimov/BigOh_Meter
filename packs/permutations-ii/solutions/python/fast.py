class Solution:
    def permuteUnique(self, nums):
        cnt, cur, out = Counter(nums), [], []
        def go():
            if len(cur) == len(nums):
                out.append(cur[:])
                return
            for x in cnt:
                if cnt[x]:
                    cnt[x] -= 1
                    cur.append(x)
                    go()
                    cur.pop()
                    cnt[x] += 1
        go()
        return out
