class Solution:
    def isValidSudoku(self, board):
        seen = set()
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v != '.':
                    marks = ((0, r, v), (1, c, v), (2, r // 3 * 3 + c // 3, v))
                    for m in marks:
                        if m in seen:
                            return False
                        seen.add(m)
        return True
