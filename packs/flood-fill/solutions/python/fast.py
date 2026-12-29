class Solution:
    def floodFill(self, image, sr, sc, color):
        old, m, n = image[sr][sc], len(image), len(image[0])
        if old == color:
            return image
        image[sr][sc], st = color, [(sr, sc)]
        while st:
            i, j = st.pop()
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and image[x][y] == old:
                    image[x][y] = color
                    st.append((x, y))
        return image
