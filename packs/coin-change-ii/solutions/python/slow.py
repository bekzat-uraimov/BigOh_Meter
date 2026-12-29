class Solution:
    def change(self, amount, coins):
        def go(i, left):
            if left == 0:
                return 1
            if left < 0 or i == len(coins):
                return 0
            return go(i, left - coins[i]) + go(i + 1, left)
        return go(0, amount)
