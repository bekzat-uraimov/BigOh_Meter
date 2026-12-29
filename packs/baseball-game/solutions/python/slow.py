class Solution:
    def calPoints(self, operations):
        ops = list(operations)
        while 'C' in ops:
            i = ops.index('C')
            ops = ops[:i - 1] + ops[i + 1:]
        a = []
        for op in ops:
            a = a + [a[-1] + a[-2] if op == '+' else 2 * a[-1] if op == 'D' else int(op)]
        return sum(a)
