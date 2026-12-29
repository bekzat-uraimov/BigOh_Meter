class Solution:
    def frequencySort(self, s):
        return ''.join(ch * c for ch, c in Counter(s).most_common())
