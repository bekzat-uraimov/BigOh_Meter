class Solution:
    def transpose(self, matrix):
        return [list(col) for col in zip(*matrix)]
