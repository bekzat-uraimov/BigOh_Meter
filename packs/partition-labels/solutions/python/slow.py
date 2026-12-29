class Solution:
    def partitionLabels(self, s):
        out, start = [], 0
        for i in range(len(s)):
            shared = False
            for a in range(start, i + 1):
                for b in range(i + 1, len(s)):
                    if s[a] == s[b]:
                        shared = True
                        break
                if shared:
                    break
            if not shared:
                out.append(i - start + 1)
                start = i + 1
        return out
