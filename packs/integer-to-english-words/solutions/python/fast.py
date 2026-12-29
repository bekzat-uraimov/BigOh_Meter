class Solution:
    def numberToWords(self, num):
        if num == 0:
            return 'Zero'
        small = ('One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen '
                 'Fifteen Sixteen Seventeen Eighteen Nineteen').split()
        tens = 'Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety'.split()
        def three(x):
            out = []
            if x >= 100:
                out += [small[x // 100 - 1], 'Hundred']
                x %= 100
            if x >= 20:
                out.append(tens[x // 10 - 2])
                x %= 10
            if x:
                out.append(small[x - 1])
            return out
        parts, i = [], 0
        while num:
            num, x = divmod(num, 1000)
            if x:
                parts = three(x) + ([['Thousand'], ['Million'], ['Billion']][i - 1] if i else []) + parts
            i += 1
        return ' '.join(parts)
