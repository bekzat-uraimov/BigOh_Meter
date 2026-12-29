class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        sizes = {len(w) for w in words}
        memo = {len(s): ['']}
        def go(i):
            if i not in memo:
                memo[i] = [s[i:i + k] + (' ' + r if r else '') for k in sizes
                           if i + k <= len(s) and s[i:i + k] in words for r in go(i + k)]
            return memo[i]
        return go(0)
