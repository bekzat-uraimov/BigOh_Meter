class Solution:
    def exist(self, board, word):
        m, n = len(board), len(board[0])
        if Counter(word) - Counter(ch for row in board for ch in row):
            return False
        if sum(row.count(word[0]) for row in board) > sum(row.count(word[-1]) for row in board):
            word = word[::-1]
        def go(i, j, k):
            if board[i][j] != word[k]:
                return False
            if k == len(word) - 1:
                return True
            board[i][j] = '#'
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and go(x, y, k + 1):
                    board[i][j] = word[k]
                    return True
            board[i][j] = word[k]
            return False
        return any(go(i, j, 0) for i in range(m) for j in range(n))
