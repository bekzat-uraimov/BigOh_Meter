class Solution:
    def checkIfPangram(self, sentence):
        for k in range(97, 123):
            found = False
            for ch in sentence:
                if ord(ch) == k:
                    found = True
            if not found:
                return False
        return True
