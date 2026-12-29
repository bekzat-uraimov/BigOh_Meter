class Solution:
    def numberOfSteps(self, num):
        return num.bit_length() + bin(num).count('1') - 1 if num else 0
