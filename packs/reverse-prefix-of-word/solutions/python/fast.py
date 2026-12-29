class Solution:
    def reversePrefix(self, word, ch):
        i = word.find(ch) + 1
        return word[:i][::-1] + word[i:]
