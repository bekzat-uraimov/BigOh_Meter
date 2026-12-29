class Solution:
    def topKFrequent(self, words, k):
        left, out = list(set(words)), []
        for _ in range(k):
            best = min(left, key=lambda w: (-words.count(w), w))
            left.remove(best)
            out.append(best)
        return out
