class Solution:
    def backspaceCompare(self, s, t):
        def letters(x):
            skip = 0
            for ch in reversed(x):
                if ch == '#':
                    skip += 1
                elif skip:
                    skip -= 1
                else:
                    yield ch
        return all(a == b for a, b in itertools.zip_longest(letters(s), letters(t)))
