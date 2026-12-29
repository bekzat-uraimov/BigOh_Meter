class Solution:
    def reverseWords(self, s):
        res, w = [], ''
        for ch in s:
            if ch == ' ':
                res.append(w)
                w = ''
            else:
                w = ch + w
        return ' '.join(res + [w])
