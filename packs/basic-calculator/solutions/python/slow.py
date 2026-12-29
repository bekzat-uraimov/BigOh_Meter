class Solution:
    def calculate(self, s):
        def flat(e):
            total, sign, i = 0, 1, 0
            while i < len(e):
                if e[i].isdigit():
                    j = i
                    while j < len(e) and e[j].isdigit():
                        j += 1
                    total += sign * int(e[i:j])
                    sign, i = 1, j
                else:
                    if e[i] == '-':
                        sign = -sign
                    i += 1
            return total
        s = s.replace(' ', '')
        while '(' in s:
            j = s.index(')')
            i = s.rindex('(', 0, j)
            s = s[:i] + str(flat(s[i + 1:j])) + s[j + 1:]
        return flat(s)
