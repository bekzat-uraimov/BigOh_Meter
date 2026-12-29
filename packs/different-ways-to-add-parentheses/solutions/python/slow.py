class Solution:
    def diffWaysToCompute(self, expression):
        out = []
        for i, ch in enumerate(expression):
            if ch in '+-*':
                for a in self.diffWaysToCompute(expression[:i]):
                    for b in self.diffWaysToCompute(expression[i + 1:]):
                        out.append(a + b if ch == '+' else a - b if ch == '-' else a * b)
        return out or [int(expression)]
