class Solution:
    def mergeAlternately(self, word1, word2):
        res = ''
        for i in range(max(len(word1), len(word2)) - 1, -1, -1):
            res = word1[i:i + 1] + word2[i:i + 1] + res
        return res
