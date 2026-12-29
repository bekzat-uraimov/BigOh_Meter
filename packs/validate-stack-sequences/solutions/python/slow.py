class Solution:
    def validateStackSequences(self, pushed, popped):
        pos = [pushed.index(x) for x in popped]
        for i in range(len(pos)):
            last = pos[i]
            for j in range(i + 1, len(pos)):
                if pos[j] < pos[i]:
                    if pos[j] > last:
                        return False
                    last = pos[j]
        return True
