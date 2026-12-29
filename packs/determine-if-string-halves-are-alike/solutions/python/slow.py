class Solution:
    def halvesAreAlike(self, s):
        a, b = s[:len(s) // 2], s[len(s) // 2:]
        def cut(t):
            for i in range(len(t)):
                if t[i] in 'aeiouAEIOU':
                    return t[:i] + t[i + 1:]
            return None
        while True:
            a, b = cut(a), cut(b)
            if a is None or b is None:
                return a is b
