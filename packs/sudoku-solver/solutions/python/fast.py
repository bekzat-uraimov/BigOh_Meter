class Solution:
    def solveSudoku(self, board):
        rows, cols, boxes, empty = [0] * 9, [0] * 9, [0] * 9, []
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    empty.append((r, c))
                else:
                    b = 1 << int(board[r][c])
                    rows[r] |= b
                    cols[c] |= b
                    boxes[r // 3 * 3 + c // 3] |= b
        def go():
            if not empty:
                return True
            best, k = None, 10
            for i, (r, c) in enumerate(empty):
                free = 1022 & ~(rows[r] | cols[c] | boxes[r // 3 * 3 + c // 3])
                cnt = bin(free).count('1')
                if cnt < k:
                    best, k, options = i, cnt, free
            empty[best], empty[-1] = empty[-1], empty[best]
            r, c = empty.pop()
            while options:
                b = options & -options
                options ^= b
                rows[r] ^= b
                cols[c] ^= b
                boxes[r // 3 * 3 + c // 3] ^= b
                board[r][c] = str(b.bit_length() - 1)
                if go():
                    return True
                rows[r] ^= b
                cols[c] ^= b
                boxes[r // 3 * 3 + c // 3] ^= b
            board[r][c] = '.'
            empty.append((r, c))
            return False
        go()
