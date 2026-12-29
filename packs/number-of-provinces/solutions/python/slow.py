class Solution:
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        label, changed = list(range(n)), True
        while changed:
            changed = False
            for i in range(n - 1, -1, -1):
                for j in range(n):
                    if isConnected[i][j] and label[j] < label[i]:
                        label[i] = label[j]
                        changed = True
        return len(set(label))
