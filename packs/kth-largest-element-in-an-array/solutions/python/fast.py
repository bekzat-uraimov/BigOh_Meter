class Solution:
    def findKthLargest(self, nums, k):
        while True:
            p = random.choice(nums)
            big = [x for x in nums if x > p]
            same = nums.count(p)
            if k <= len(big):
                nums = big
            elif k <= len(big) + same:
                return p
            else:
                k -= len(big) + same
                nums = [x for x in nums if x < p]
