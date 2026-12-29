class Solution:
    def flipAndInvertImage(self, image):
        out = []
        for row in image:
            new = []
            for x in row:
                new = [1 - x] + new
            out.append(new)
        return out
