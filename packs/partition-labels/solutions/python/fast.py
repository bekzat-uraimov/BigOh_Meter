class Solution:
    def partitionLabels(self, s):
        last = {ch: i for i, ch in enumerate(s)}
        out, start, end = [], 0, 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                out.append(i - start + 1)
                start = i + 1
        return out
