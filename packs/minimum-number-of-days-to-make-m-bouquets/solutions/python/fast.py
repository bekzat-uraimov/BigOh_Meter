class Solution:
    def minDays(self, bloomDay, m, k):
        if m * k > len(bloomDay):
            return -1
        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            mid = (l + r) // 2
            made = run = 0
            for x in bloomDay:
                run = run + 1 if x <= mid else 0
                if run == k:
                    made += 1
                    run = 0
            if made >= m:
                r = mid
            else:
                l = mid + 1
        return l
