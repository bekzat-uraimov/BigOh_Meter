class Solution:
    def openLock(self, deadends, target):
        dead = set(deadends)
        if '0000' in dead:
            return -1
        a, b, steps = {'0000'}, {target}, 0
        dead |= {'0000', target}
        if a == b:
            return 0
        while a and b:
            if len(a) > len(b):
                a, b = b, a
            nxt = set()
            for w in a:
                for i in range(4):
                    for d in (1, 9):
                        x = w[:i] + str((int(w[i]) + d) % 10) + w[i + 1:]
                        if x in b:
                            return steps + 1
                        if x not in dead:
                            dead.add(x)
                            nxt.add(x)
            a, steps = nxt, steps + 1
        return -1
