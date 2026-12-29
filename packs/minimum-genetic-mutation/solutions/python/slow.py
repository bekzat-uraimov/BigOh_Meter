class Solution:
    def minMutation(self, startGene, endGene, bank):
        best = float('inf')
        def go(g, used, steps):
            nonlocal best
            if g == endGene:
                best = min(best, steps)
                return
            for i, m in enumerate(bank):
                if i not in used and sum(a != b for a, b in zip(g, m)) == 1:
                    go(m, used | {i}, steps + 1)
        go(startGene, frozenset(), 0)
        return best if best < float('inf') else -1
