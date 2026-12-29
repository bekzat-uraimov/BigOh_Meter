class Solution:
    def permute(self, nums):
        out = []

        def go(order):
            if len(order) == len(nums):
                if len(set(order)) == len(nums):
                    out.append(order)
                return
            for x in nums:
                go(order + [x])

        go([])
        return out
