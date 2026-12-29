class Solution:
    def totalFruit(self, fruits):
        best = 0
        for i in range(len(fruits)):
            kinds, j = set(), i
            while j < len(fruits) and len(kinds | {fruits[j]}) < 3:
                kinds.add(fruits[j])
                j += 1
            best = max(best, j - i)
        return best
