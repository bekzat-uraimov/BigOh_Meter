class Solution:
    def mostWordsFound(self, sentences):
        return max(s.count(' ') for s in sentences) + 1
