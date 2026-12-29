class Solution:
    def plusOne(self, digits):
        n = len(digits)
        out = [0] * n
        for i in range(n):
            nines = 0
            for j in range(i + 1, n):
                nines += digits[j] == 9
            changes = nines == n - 1 - i
            out[i] = (digits[i] + changes) % 10
        return out if any(out) else [1] + out
