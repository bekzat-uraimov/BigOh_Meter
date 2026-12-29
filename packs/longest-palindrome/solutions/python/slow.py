class Solution:
    def longestPalindrome(self, s):
        pool, pairs = [], 0
        for ch in s:
            for i in range(len(pool)):
                if pool[i] == ch:
                    pool.pop(i)
                    pairs += 1
                    break
            else:
                pool.append(ch)
        return 2 * pairs + (len(pool) > 0)
