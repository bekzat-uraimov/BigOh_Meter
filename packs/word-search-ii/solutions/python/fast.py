class Solution:
    def findWords(self, board, words):
        root = {}
        for w in words:
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node['$'] = w
        m, n, out = len(board), len(board[0]), []
        def go(i, j, parent):
            ch = board[i][j]
            node = parent[ch]
            if '$' in node:
                out.append(node.pop('$'))
            board[i][j] = '#'
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < m and 0 <= y < n and board[x][y] in node:
                    go(x, y, node)
            board[i][j] = ch
            if not node:
                del parent[ch]
        for i in range(m):
            for j in range(n):
                if board[i][j] in root:
                    go(i, j, root)
        return out
