class Solution:
    def lengthOfLongestSubstring(self, s):
        last, l, best = {}, 0, 0
        for r, ch in enumerate(s):
            if last.get(ch, -1) >= l:
                l = last[ch] + 1
            last[ch] = r
            best = max(best, r - l + 1)
        return best
