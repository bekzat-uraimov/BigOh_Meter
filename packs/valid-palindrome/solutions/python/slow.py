class Solution:
    def isPalindrome(self, s):
        def letter(k):
            for ch in s:
                if ch.isalnum():
                    if k == 0:
                        return ch.lower()
                    k -= 1

        n = sum(ch.isalnum() for ch in s)
        for i in range(n // 2):
            if letter(i) != letter(n - 1 - i):
                return False
        return True
