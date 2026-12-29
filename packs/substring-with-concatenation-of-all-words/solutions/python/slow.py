class Solution:
    def findSubstring(self, s, words):
        L, k, need, out = len(words[0]), len(words), Counter(words), []
        for i in range(len(s) - L * k + 1):
            if Counter(s[i + j * L:i + j * L + L] for j in range(k)) == need:
                out.append(i)
        return out
