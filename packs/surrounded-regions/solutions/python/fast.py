class Solution:
    def solve(self, board):
        m, n = len(board), len(board[0])
        st = [(i, j) for i in range(m) for j in range(n)
              if (i in (0, m - 1) or j in (0, n - 1)) and board[i][j] == 'O']
        while st:
            x, y = st.pop()
            if 0 <= x < m and 0 <= y < n and board[x][y] == 'O':
                board[x][y] = 'S'
                st += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        for row in board:
            for j in range(n):
                row[j] = 'O' if row[j] == 'S' else 'X'
