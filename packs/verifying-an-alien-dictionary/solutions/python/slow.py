class Solution:
    def isAlienSorted(self, words, order):
        for i in range(len(words)):
            for j in range(i):
                if [order.index(ch) for ch in words[j]] > [order.index(ch) for ch in words[i]]:
                    return False
        return True
