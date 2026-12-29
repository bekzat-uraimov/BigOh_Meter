class Solution:
    def suggestedProducts(self, products, searchWord):
        products.sort()
        out, p, i = [], '', 0
        for ch in searchWord:
            p += ch
            i = bisect.bisect_left(products, p, i)
            out.append([w for w in products[i:i + 3] if w.startswith(p)])
        return out
