class Solution:
    def isNumber(self, s):
        def integer(t):
            return re.fullmatch(r'[+-]?[0-9]+', t) is not None
        def decimal(t):
            return re.fullmatch(r'[+-]?([0-9]+\.[0-9]*|\.[0-9]+)', t) is not None
        if integer(s) or decimal(s):
            return True
        for i in range(len(s)):
            a, b = s[:i], s[i + 1:]
            if (integer(a) or decimal(a)) and integer(b) and s[i] in 'eE':
                return True
        return False
