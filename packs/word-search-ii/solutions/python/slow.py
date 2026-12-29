class Solution:
    def findWords(self, board, words):
        m, n = len(board), len(board[0])
        def go(i, j, w, k):
            if k == len(w):
                return True
            if not (0 <= i < m and 0 <= j < n) or board[i][j] != w[k]:
                return False
            board[i][j] = '#'
            found = any([go(i + 1, j, w, k + 1), go(i - 1, j, w, k + 1), go(i, j + 1, w, k + 1), go(i, j - 1, w, k + 1)])
            board[i][j] = w[k]
            return found
        return [w for w in words if any(go(i, j, w, 0) for i in range(m) for j in range(n))]
