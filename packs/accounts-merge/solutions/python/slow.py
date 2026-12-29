class Solution:
    def accountsMerge(self, accounts):
        a = [[x[0], set(x[1:])] for x in accounts]
        changed = True
        while changed:
            changed = False
            for i in range(len(a)):
                for j in range(len(a) - 1, i, -1):
                    if a[i][1] & a[j][1]:
                        a[i][1] |= a[j][1]
                        a.pop(j)
                        changed = True
        return [[n] + sorted(s) for n, s in a]
