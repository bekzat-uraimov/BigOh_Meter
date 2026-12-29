class Solution:
    def minDays(self, bloomDay, m, k):
        if m * k > len(bloomDay):
            return -1
        for day in sorted(set(bloomDay)):
            made = run = 0
            for x in bloomDay:
                run = run + 1 if x <= day else 0
                if run == k:
                    made += 1
                    run = 0
            if made >= m:
                return day
