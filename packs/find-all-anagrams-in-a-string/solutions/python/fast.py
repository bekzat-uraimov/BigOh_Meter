class Solution:
    def findAnagrams(self, s, p):
        need, k, miss, out = Counter(p), len(p), len(p), []
        for i, ch in enumerate(s):
            if need[ch] > 0:
                miss -= 1
            need[ch] -= 1
            if i >= k:
                old = s[i - k]
                need[old] += 1
                if need[old] > 0:
                    miss += 1
            if miss == 0:
                out.append(i - k + 1)
        return out
