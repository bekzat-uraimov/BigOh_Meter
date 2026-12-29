class Solution:
    def solveSudoku(self, board):
        def ok(r, c, v):
            for k in range(9):
                if board[r][k] == v or board[k][c] == v or board[r // 3 * 3 + k // 3][c // 3 * 3 + k % 3] == v:
                    return False
            return True
        def go(k):
            while k < 81 and board[k // 9][k % 9] != '.':
                k += 1
            if k == 81:
                return True
            for v in '123456789':
                if ok(k // 9, k % 9, v):
                    board[k // 9][k % 9] = v
                    if go(k + 1):
                        return True
            board[k // 9][k % 9] = '.'
            return False
        go(0)
