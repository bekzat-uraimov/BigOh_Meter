class Solution:
    def reverseWords(self, s):
        out = []
        for i in range(len(s.split())):
            out.append(s.split()[-1 - i])
        return ' '.join(out)
