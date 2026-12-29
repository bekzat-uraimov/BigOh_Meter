class Solution:
    def titleToNumber(self, columnTitle):
        cur, c = 'A', 1
        while cur != columnTitle:
            i = len(cur) - 1
            while i >= 0 and cur[i] == 'Z':
                i -= 1
            z = 'A' * (len(cur) - 1 - i)
            cur = cur[:i] + chr(ord(cur[i]) + 1) + z if i >= 0 else 'A' + z
            c += 1
        return c
