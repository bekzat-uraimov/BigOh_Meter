class Solution:
    def romanToInt(self, s):
        table = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'),
                 (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
        for num in range(1, 4000):
            r, x = '', num
            for v, sym in table:
                while x >= v:
                    r += sym
                    x -= v
            if r == s:
                return num
