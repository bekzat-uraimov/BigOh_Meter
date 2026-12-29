class Solution:
    def intToRoman(self, num):
        table = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'),
                 (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
        out = []
        for v, sym in table:
            q, num = divmod(num, v)
            out.append(sym * q)
        return ''.join(out)
