class Solution:
    def largestNumber(self, nums):
        a = list(map(str, nums))
        for end in range(len(a) - 1, 0, -1):
            for i in range(end):
                if a[i] + a[i + 1] < a[i + 1] + a[i]:
                    a[i], a[i + 1] = a[i + 1], a[i]
        return ''.join(a).lstrip('0') or '0'
