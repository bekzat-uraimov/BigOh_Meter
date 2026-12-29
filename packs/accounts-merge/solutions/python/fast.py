class Solution:
    def accountsMerge(self, accounts):
        p, owner = list(range(len(accounts))), {}
        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for i, a in enumerate(accounts):
            for e in a[1:]:
                if e in owner:
                    p[find(i)] = find(owner[e])
                else:
                    owner[e] = i
        groups = defaultdict(list)
        for e, i in owner.items():
            groups[find(i)].append(e)
        return [[accounts[i][0]] + sorted(es) for i, es in groups.items()]
