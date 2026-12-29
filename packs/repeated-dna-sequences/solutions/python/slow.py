class Solution:
    def findRepeatedDnaSequences(self, s):
        out = []
        for i in range(len(s) - 9):
            w = s[i:i + 10]
            if w not in out and s.find(w, i + 1) >= 0:
                out.append(w)
        return out
