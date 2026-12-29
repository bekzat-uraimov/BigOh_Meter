class Solution:
    def calculate(self, s):
        t = re.findall(r'\d+|[-+*/]', s)
        for ops in ('*/', '+-'):
            i = 1
            while i < len(t):
                if t[i] in ops:
                    a, b = int(t[i - 1]), int(t[i + 1])
                    r = a * b if t[i] == '*' else a // b if t[i] == '/' else a + b if t[i] == '+' else a - b
                    t = t[:i - 1] + [str(r)] + t[i + 2:]
                else:
                    i += 2
        return int(t[0])
