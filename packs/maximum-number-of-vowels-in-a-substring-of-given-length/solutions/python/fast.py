class Solution:
    def maxVowels(self, s, k):
        v = set('aeiou')
        c = best = sum(ch in v for ch in s[:k])
        for i in range(k, len(s)):
            c += (s[i] in v) - (s[i - k] in v)
            if c > best:
                best = c
        return best
