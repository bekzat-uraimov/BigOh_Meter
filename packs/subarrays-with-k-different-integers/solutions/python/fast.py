class Solution:
    def subarraysWithKDistinct(self, nums, k):
        def at_most(k):
            cnt, l, total = defaultdict(int), 0, 0
            for r, x in enumerate(nums):
                if not cnt[x]:
                    k -= 1
                cnt[x] += 1
                while k < 0:
                    cnt[nums[l]] -= 1
                    if not cnt[nums[l]]:
                        k += 1
                    l += 1
                total += r - l + 1
            return total
        return at_most(k) - at_most(k - 1)
