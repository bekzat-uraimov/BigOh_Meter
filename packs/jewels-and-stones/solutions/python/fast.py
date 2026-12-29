class Solution:
    def numJewelsInStones(self, jewels, stones):
        js = set(jewels)
        return sum(ch in js for ch in stones)
