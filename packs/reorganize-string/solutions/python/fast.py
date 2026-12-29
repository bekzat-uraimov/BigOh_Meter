class Solution:
    def reorganizeString(self, s):
        c = Counter(s).most_common()
        if c[0][1] > (len(s) + 1) // 2:
            return ''
        letters = [ch for ch, k in c for _ in range(k)]
        out, half = [''] * len(s), (len(s) + 1) // 2
        out[::2], out[1::2] = letters[:half], letters[half:]
        return ''.join(out)
