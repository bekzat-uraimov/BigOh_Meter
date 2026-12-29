class Solution:
    def partition(self, s):
        out = []
        for mask in range(1 << (len(s) - 1)):
            parts, cur = [], s[0]
            for i in range(1, len(s)):
                if mask >> (i - 1) & 1:
                    parts.append(cur)
                    cur = ''
                cur += s[i]
            parts.append(cur)
            if all(p == p[::-1] for p in parts):
                out.append(parts)
        return out
