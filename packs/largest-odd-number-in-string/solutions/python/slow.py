class Solution:
    def largestOddNumber(self, num):
        while num and num[-1] not in '13579':
            num = num[:-1]
        return num
