class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        sizes = {len(w) for w in words}
        ok = [True] + [False] * len(s)
        for i in range(1, len(s) + 1):
            ok[i] = any(k <= i and ok[i - k] and s[i - k:i] in words for k in sizes)
        return ok[-1]
