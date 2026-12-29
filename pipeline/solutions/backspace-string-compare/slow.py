class Solution:
    def backspaceCompare(self, s, t):
        def clean(x):
            kept = []
            for i in range(len(x)):
                open_marks = 0
                alive = x[i] != '#'
                for j in range(i + 1, len(x)):
                    if not alive:
                        break
                    if x[j] != '#':
                        open_marks += 1
                    elif open_marks:
                        open_marks -= 1
                    else:
                        alive = False
                if alive:
                    kept.append(x[i])
            return kept
        return clean(s) == clean(t)
