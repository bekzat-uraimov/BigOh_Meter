class Solution:
    def firstPalindrome(self, words):
        found = ''
        for w in words:
            back = ''
            for ch in w:
                back = ch + back
            if back == w and not found:
                found = w
        return found
