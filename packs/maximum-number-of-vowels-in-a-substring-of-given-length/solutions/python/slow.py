class Solution:
    def maxVowels(self, s, k):
        return max(sum(ch in 'aeiou' for ch in s[i:i + k]) for i in range(len(s) - k + 1))
