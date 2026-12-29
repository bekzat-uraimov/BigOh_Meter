class Solution:
    def isValidSudoku(self, board):
        for a in range(81):
            for b in range(a + 1, 81):
                r, c, x, y = a // 9, a % 9, b // 9, b % 9
                if board[r][c] != '.' and board[r][c] == board[x][y]:
                    if r == x or c == y or (r // 3 == x // 3 and c // 3 == y // 3):
                        return False
        return True
