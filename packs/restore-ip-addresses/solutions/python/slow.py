class Solution:
    def restoreIpAddresses(self, s):
        out, n = [], len(s)
        for i in range(1, n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    parts = [s[:i], s[i:j], s[j:k], s[k:]]
                    if all(int(p) < 256 and str(int(p)) == p for p in parts):
                        out.append('.'.join(parts))
        return out
