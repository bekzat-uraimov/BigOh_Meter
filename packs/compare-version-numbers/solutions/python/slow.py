class Solution:
    def compareVersion(self, version1, version2):
        for k in range(max(version1.count('.'), version2.count('.')) + 1):
            a = int((version1.split('.')[k:k + 1] or ['0'])[0])
            b = int((version2.split('.')[k:k + 1] or ['0'])[0])
            if a != b:
                return 1 if a > b else -1
        return 0
