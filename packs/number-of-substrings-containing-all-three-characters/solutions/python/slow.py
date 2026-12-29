class Solution:
    def numberOfSubstrings(self, s):
        c = 0
        for i in range(len(s)):
            seen = set()
            for j in range(i, len(s)):
                seen.add(s[j])
                if len(seen) == 3:
                    c += len(s) - j
                    break
        return c
