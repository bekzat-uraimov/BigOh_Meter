class Solution:
    def findCenter(self, edges):
        deg = Counter(x for e in edges for x in e)
        return max(deg, key=deg.get)
