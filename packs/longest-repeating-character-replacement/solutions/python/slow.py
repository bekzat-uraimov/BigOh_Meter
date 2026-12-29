class Solution:
    def characterReplacement(self, s, k):
        best = 0
        for i in range(len(s)):
            cnt, top = defaultdict(int), 0
            for j in range(i, len(s)):
                cnt[s[j]] += 1
                top = max(top, cnt[s[j]])
                if j - i + 1 - top <= k:
                    best = max(best, j - i + 1)
        return best
