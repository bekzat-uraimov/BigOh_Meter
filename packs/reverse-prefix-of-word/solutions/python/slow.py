class Solution:
    def reversePrefix(self, word, ch):
        pre = ''
        for i, c in enumerate(word):
            pre = c + pre
            if c == ch:
                return pre + word[i + 1:]
        return word
