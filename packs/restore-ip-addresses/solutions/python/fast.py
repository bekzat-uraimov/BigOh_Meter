class Solution:
    def restoreIpAddresses(self, s):
        out = []
        def go(i, parts):
            if len(parts) == 4:
                if i == len(s):
                    out.append('.'.join(parts))
                return
            left = 4 - len(parts)
            if not left <= len(s) - i <= 3 * left:
                return
            for k in range(1, 4):
                p = s[i:i + k]
                if len(p) == k and (k == 1 or p[0] != '0') and int(p) < 256:
                    go(i + k, parts + [p])
        go(0, [])
        return out
