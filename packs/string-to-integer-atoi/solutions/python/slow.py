class Solution:
    def myAtoi(self, s):
        s = s.lstrip(' ')
        for end in range(len(s), 0, -1):
            if re.fullmatch(r'[+-]?[0-9]+', s[:end]):
                return max(-2**31, min(2**31 - 1, int(s[:end])))
        return 0
