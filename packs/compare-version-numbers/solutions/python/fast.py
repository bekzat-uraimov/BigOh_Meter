class Solution:
    def compareVersion(self, version1, version2):
        i = j = 0
        while i < len(version1) or j < len(version2):
            a = b = 0
            while i < len(version1) and version1[i] != '.':
                a = a * 10 + int(version1[i])
                i += 1
            while j < len(version2) and version2[j] != '.':
                b = b * 10 + int(version2[j])
                j += 1
            if a != b:
                return 1 if a > b else -1
            i += 1
            j += 1
        return 0
