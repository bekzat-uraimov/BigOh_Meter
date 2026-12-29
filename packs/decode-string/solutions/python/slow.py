class Solution:
    def decodeString(self, s):
        while '[' in s:
            s = re.sub(r'(\d+)\[([a-z]*)\]', lambda m: m[2] * int(m[1]), s, count=1)
        return s
