class Solution:
    def suggestedProducts(self, products, searchWord):
        out = []
        for k in range(1, len(searchWord) + 1):
            out.append(sorted(w for w in products if w[:k] == searchWord[:k])[:3])
        return out
