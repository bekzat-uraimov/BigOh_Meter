class Solution:
    def reverseVowels(self, s):
        vowels = [ch for ch in s if ch in 'aeiouAEIOU'][::-1]
        res = []
        for ch in s:
            if ch in 'aeiouAEIOU':
                res.append(vowels[0])
                vowels = vowels[1:]
            else:
                res.append(ch)
        return ''.join(res)
