class Solution:
    def canConstruct(self, ransomNote, magazine):
        pool = list(magazine)
        for ch in ransomNote:
            for i in range(len(pool)):
                if pool[i] == ch:
                    pool.pop(i)
                    break
            else:
                return False
        return True
