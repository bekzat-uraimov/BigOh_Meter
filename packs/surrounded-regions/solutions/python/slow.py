class Solution:
    def solve(self, board):
        m, n = len(board), len(board[0])
        old = [row[:] for row in board]
        def escapes(i, j):
            seen, st = {(i, j)}, [(i, j)]
            found = False
            while st:
                x, y = st.pop()
                if x in (0, m - 1) or y in (0, n - 1):
                    found = True
                for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= c[0] < m and 0 <= c[1] < n and old[c[0]][c[1]] == 'O' and c not in seen:
                        seen.add(c)
                        st.append(c)
            return found
        for i in range(m):
            for j in range(n):
                if old[i][j] == 'O' and not escapes(i, j):
                    board[i][j] = 'X'
