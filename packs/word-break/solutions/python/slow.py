class Solution:
    def wordBreak(self, s, wordDict):
        def go(i):
            if i == len(s):
                return True
            return any(s.startswith(w, i) and go(i + len(w)) for w in wordDict)
        return go(0)
