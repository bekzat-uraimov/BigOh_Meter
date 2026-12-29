class Solution:
    def checkInclusion(self, s1, s2):
        need, k, miss = Counter(s1), len(s1), len(s1)
        for i, ch in enumerate(s2):
            if need[ch] > 0:
                miss -= 1
            need[ch] -= 1
            if i >= k:
                old = s2[i - k]
                need[old] += 1
                if need[old] > 0:
                    miss += 1
            if miss == 0:
                return True
        return False
