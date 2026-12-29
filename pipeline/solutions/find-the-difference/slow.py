class Solution:
    def findTheDifference(self, s, t):
        for ch in t:
            extra = 0
            for x in t:
                if x == ch:
                    extra += 1
            for x in s:
                if x == ch:
                    extra -= 1
            if extra:
                return ch
