class Solution:
    def floodFill(self, image, sr, sc, color):
        m, n = len(image), len(image[0])
        area, changed = {(sr, sc)}, True
        while changed:
            changed = False
            for i in range(m - 1, -1, -1):
                for j in range(n - 1, -1, -1):
                    if (i, j) not in area and image[i][j] == image[sr][sc]:
                        if any(c in area for c in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))):
                            area.add((i, j))
                            changed = True
        for i, j in area:
            image[i][j] = color
        return image
