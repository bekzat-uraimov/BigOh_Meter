class Solution:
    def evalRPN(self, tokens):
        tokens = list(tokens)
        while len(tokens) > 1:
            i = 0
            while tokens[i] not in ('+', '-', '*', '/'):
                i += 1
            a, b, t = int(tokens[i - 2]), int(tokens[i - 1]), tokens[i]
            r = a + b if t == '+' else a - b if t == '-' else a * b if t == '*' else int(a / b)
            tokens = tokens[:i - 2] + [str(r)] + tokens[i + 1:]
        return int(tokens[0])
