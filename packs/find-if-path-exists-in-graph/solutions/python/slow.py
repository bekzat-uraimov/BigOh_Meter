class Solution:
    def validPath(self, n, edges, source, destination):
        seen, changed = {source}, True
        while changed:
            changed = False
            for a, b in edges:
                if (a in seen) != (b in seen):
                    seen |= {a, b}
                    changed = True
        return destination in seen
