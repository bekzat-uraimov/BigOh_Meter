class Solution:
    def commonChars(self, words):
        pools, out = [list(w) for w in words], []
        for ch in words[0]:
            if all(ch in p for p in pools):
                for p in pools:
                    p.remove(ch)
                out.append(ch)
        return out
