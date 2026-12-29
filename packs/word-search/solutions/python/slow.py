class Solution:
    def exist(self, board, word):
        m, n = len(board), len(board[0])
        paths = [((i, j),) for i in range(m) for j in range(n) if board[i][j] == word[0]]
        for ch in word[1:]:
            nxt = []
            for p in paths:
                i, j = p[-1]
                for c in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if 0 <= c[0] < m and 0 <= c[1] < n and board[c[0]][c[1]] == ch and c not in p:
                        nxt.append(p + (c,))
            paths = nxt
        return bool(paths)
