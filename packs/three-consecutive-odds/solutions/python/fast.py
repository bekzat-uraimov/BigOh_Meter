class Solution:
    def threeConsecutiveOdds(self, arr):
        run = 0
        for x in arr:
            run = run + 1 if x % 2 else 0
            if run == 3:
                return True
        return False
