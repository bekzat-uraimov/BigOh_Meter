class Solution:
    def reverseVowels(self, s):
        a, l, r, v = list(s), 0, len(s) - 1, set('aeiouAEIOU')
        while l < r:
            if a[l] not in v:
                l += 1
            elif a[r] not in v:
                r -= 1
            else:
                a[l], a[r] = a[r], a[l]
                l += 1
                r -= 1
        return ''.join(a)
