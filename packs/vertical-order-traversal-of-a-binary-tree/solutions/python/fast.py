class Solution:
    def verticalTraversal(self, root):
        cols, st = defaultdict(list), [(root, 0, 0)]
        while st:
            x, r, c = st.pop()
            cols[c].append((r, x.val))
            if x.left:
                st.append((x.left, r + 1, c - 1))
            if x.right:
                st.append((x.right, r + 1, c + 1))
        return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]
