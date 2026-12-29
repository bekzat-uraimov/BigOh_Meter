class Solution:
    def findSubstring(self, s, words):
        L, k, need, out = len(words[0]), len(words), Counter(words), []
        for off in range(L):
            l, have, cnt = off, defaultdict(int), 0
            for r in range(off, len(s) - L + 1, L):
                w = s[r:r + L]
                if w not in need:
                    have.clear()
                    cnt, l = 0, r + L
                    continue
                have[w] += 1
                cnt += 1
                while have[w] > need[w]:
                    have[s[l:l + L]] -= 1
                    cnt -= 1
                    l += L
                if cnt == k:
                    out.append(l)
        return out
