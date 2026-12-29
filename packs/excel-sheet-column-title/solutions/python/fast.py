class Solution:
    def convertToTitle(self, columnNumber):
        out = []
        while columnNumber:
            columnNumber, r = divmod(columnNumber - 1, 26)
            out.append(chr(65 + r))
        return ''.join(reversed(out))
