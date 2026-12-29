class Solution:
    def characterReplacement(self, s, k):
        cnt, l, top = defaultdict(int), 0, 0
        for r, ch in enumerate(s):
            cnt[ch] += 1
            top = max(top, cnt[ch])
            if r - l + 1 - top > k:
                cnt[s[l]] -= 1
                l += 1
        return len(s) - l
