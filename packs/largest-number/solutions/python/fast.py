class Solution:
    def largestNumber(self, nums):
        a = sorted(map(str, nums), key=functools.cmp_to_key(lambda x, y: (x + y < y + x) - (x + y > y + x)))
        return '0' if a[0] == '0' else ''.join(a)
