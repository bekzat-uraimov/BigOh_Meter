class Solution:
    def removeDuplicateLetters(self, s):
        res = ''
        while s:
            for ch in sorted(set(s)):
                rest = s[s.index(ch):]
                if all(c in rest for c in s):
                    res = res + ch
                    s = rest.replace(ch, '')
                    break
        return res
