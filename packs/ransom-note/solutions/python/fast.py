class Solution:
    def canConstruct(self, ransomNote, magazine):
        cnt = Counter(magazine)
        for ch in ransomNote:
            if cnt[ch] == 0:
                return False
            cnt[ch] -= 1
        return True
