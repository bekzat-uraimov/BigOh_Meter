class Solution:
    def maxOperations(self, nums, k):
        a, c = list(nums), 0
        while a:
            x = a.pop()
            if k - x in a:
                a.remove(k - x)
                c += 1
        return c
