class Solution:
    def findRepeatedDnaSequences(self, s):
        seen, twice = set(), set()
        for i in range(len(s) - 9):
            w = s[i:i + 10]
            if w in seen:
                twice.add(w)
            seen.add(w)
        return list(twice)
