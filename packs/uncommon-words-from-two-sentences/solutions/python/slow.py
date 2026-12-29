class Solution:
    def uncommonFromSentences(self, s1, s2):
        a = s1.split(' ') + s2.split(' ')
        return [w for w in a if a.count(w) == 1]
