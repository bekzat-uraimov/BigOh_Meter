class Solution:
    def lastStoneWeight(self, stones):
        while len(stones) > 1:
            stones = sorted(stones)
            a, b = stones.pop(), stones.pop()
            if a != b:
                stones.append(a - b)
        return stones[0] if stones else 0
