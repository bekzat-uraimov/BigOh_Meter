class Solution:
    def getPermutation(self, n, k):
        digits, out, k = [str(i) for i in range(1, n + 1)], '', k - 1
        for i in range(n - 1, -1, -1):
            q, k = divmod(k, math.factorial(i))
            out += digits.pop(q)
        return out
