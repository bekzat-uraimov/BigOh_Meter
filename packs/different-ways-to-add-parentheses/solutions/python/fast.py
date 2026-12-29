class Solution:
    def diffWaysToCompute(self, expression):
        t = re.findall(r'\d+|\D', expression)
        memo = {}
        def go(l, r):
            if l == r:
                return [int(t[l])]
            if (l, r) not in memo:
                memo[l, r] = [a + b if t[k] == '+' else a - b if t[k] == '-' else a * b
                              for k in range(l + 1, r, 2) for a in go(l, k - 1) for b in go(k + 1, r)]
            return memo[l, r]
        return go(0, len(t) - 1)
