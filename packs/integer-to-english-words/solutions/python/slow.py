class Solution:
    def numberToWords(self, num):
        if num == 0:
            return 'Zero'
        names = ('Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen '
                 'Fifteen Sixteen Seventeen Eighteen Nineteen').split()
        res = ''
        for value, name in ((10**9, 'Billion'), (10**6, 'Million'), (1000, 'Thousand'), (100, 'Hundred')):
            c = 0
            while num >= value:
                num -= value
                c += 1
            if c:
                res = res + ' ' + self.numberToWords(c) + ' ' + name
        for value, name in ((90, 'Ninety'), (80, 'Eighty'), (70, 'Seventy'), (60, 'Sixty'), (50, 'Fifty'),
                            (40, 'Forty'), (30, 'Thirty'), (20, 'Twenty')):
            if num >= value:
                num -= value
                res = res + ' ' + name
        if num:
            res = res + ' ' + names[num]
        return res.strip()
