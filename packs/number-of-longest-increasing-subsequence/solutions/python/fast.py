class Solution:
    def findNumberOfLIS(self, nums):
        order = {x: i + 1 for i, x in enumerate(sorted(set(nums)))}
        tree = [(0, 0)] * (len(order) + 1)
        def join(a, b):
            if a[0] != b[0]:
                return max(a, b)
            return a[0], a[1] + b[1]
        total = (0, 0)
        for x in nums:
            i, best = order[x] - 1, (0, 0)
            while i:
                best = join(best, tree[i])
                i -= i & -i
            new = (best[0] + 1, max(best[1], 1))
            total = join(total, new)
            i = order[x]
            while i < len(tree):
                tree[i] = join(tree[i], new)
                i += i & -i
        return total[1]
