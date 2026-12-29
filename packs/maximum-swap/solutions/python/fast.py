class Solution:
    def maximumSwap(self, num):
        a = list(str(num))
        last = {x: i for i, x in enumerate(a)}
        for i, x in enumerate(a):
            for d in '987654321':
                if d <= x:
                    break
                if last.get(d, -1) > i:
                    j = last[d]
                    a[i], a[j] = a[j], a[i]
                    return int(''.join(a))
        return num
