class Solution:
    def minMutation(self, startGene, endGene, bank):
        left, level, steps = set(bank), [startGene], 0
        while level:
            if endGene in level:
                return steps
            nxt = []
            for g in level:
                for i in range(len(g)):
                    for ch in 'ACGT':
                        m = g[:i] + ch + g[i + 1:]
                        if m in left:
                            left.remove(m)
                            nxt.append(m)
            level = nxt
            steps += 1
        return -1
