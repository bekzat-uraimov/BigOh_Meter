class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False
        digits, back = [], []
        while x:
            digits.append(x % 10)
            back.insert(0, x % 10)
            x //= 10
        return digits == back
