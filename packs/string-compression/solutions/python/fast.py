class Solution:
    def compress(self, chars):
        k = i = 0
        while i < len(chars):
            j = i
            while j < len(chars) and chars[j] == chars[i]:
                j += 1
            chars[k] = chars[i]
            k += 1
            if j - i > 1:
                for d in str(j - i):
                    chars[k] = d
                    k += 1
            i = j
        return k
