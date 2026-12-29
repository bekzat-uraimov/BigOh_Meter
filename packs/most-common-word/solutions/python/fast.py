class Solution:
    def mostCommonWord(self, paragraph, banned):
        bad = set(banned)
        words = re.findall(r'[a-z]+', paragraph.lower())
        return Counter(w for w in words if w not in bad).most_common(1)[0][0]
