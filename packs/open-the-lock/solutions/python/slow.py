class Solution:
    def openLock(self, deadends, target):
        if '0000' in deadends:
            return -1
        seen, level, steps = {'0000'}, ['0000'], 0
        while level:
            if target in level:
                return steps
            nxt = []
            for w in level:
                for i in range(4):
                    for d in (1, 9):
                        x = w[:i] + str((int(w[i]) + d) % 10) + w[i + 1:]
                        if x not in seen and x not in deadends:
                            seen.add(x)
                            nxt.append(x)
            level, steps = nxt, steps + 1
        return -1
