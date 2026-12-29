class Solution:
    def isNumber(self, s):
        digit = dot = exp = False
        for i, ch in enumerate(s):
            if ch.isdigit():
                digit = True
            elif ch in '+-':
                if i and s[i - 1] not in 'eE':
                    return False
            elif ch == '.':
                if dot or exp:
                    return False
                dot = True
            elif ch in 'eE':
                if exp or not digit:
                    return False
                exp, digit = True, False
            else:
                return False
        return digit
