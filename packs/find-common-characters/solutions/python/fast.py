class Solution:
    def commonChars(self, words):
        c = Counter(words[0])
        for w in words[1:]:
            c &= Counter(w)
        return list(c.elements())
