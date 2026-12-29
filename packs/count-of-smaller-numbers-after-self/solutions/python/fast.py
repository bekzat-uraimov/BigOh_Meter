class Solution:
    def countSmaller(self, nums):
        out = [0] * len(nums)
        def sort(a):
            if len(a) < 2:
                return a
            m = len(a) // 2
            l, r, j, res = sort(a[:m]), sort(a[m:]), 0, []
            for x, i in l:
                while j < len(r) and r[j][0] < x:
                    res.append(r[j])
                    j += 1
                out[i] += j
                res.append((x, i))
            return res + r[j:]
        sort([(x, i) for i, x in enumerate(nums)])
        return out
