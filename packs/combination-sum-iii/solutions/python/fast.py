class Solution:
    def combinationSum3(self, k, n):
        out, cur = [], []
        def go(x, left):
            if len(cur) == k:
                if left == 0:
                    out.append(cur[:])
                return
            for y in range(x, min(9, left) + 1):
                cur.append(y)
                go(y + 1, left - y)
                cur.pop()
        go(1, n)
        return out
