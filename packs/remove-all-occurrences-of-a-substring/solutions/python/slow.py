class Solution:
    def removeOccurrences(self, s, part):
        while True:
            for i in range(len(s) - len(part) + 1):
                j = 0
                while j < len(part) and s[i + j] == part[j]:
                    j += 1
                if j == len(part):
                    s = s[:i] + s[i + j:]
                    break
            else:
                return s
