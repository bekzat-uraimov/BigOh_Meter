class Solution:
    def getPermutation(self, n, k):
        for i, p in enumerate(itertools.permutations(range(1, n + 1))):
            if i == k - 1:
                return ''.join(map(str, p))
