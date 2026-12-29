class Solution:
    def findMode(self, root):
        out, best, cur, prev, st = [], 0, 0, None, []
        while st or root:
            while root:
                st.append(root)
                root = root.left
            root = st.pop()
            cur = cur + 1 if root.val == prev else 1
            prev = root.val
            if cur > best:
                best, out = cur, [prev]
            elif cur == best:
                out.append(prev)
            root = root.right
        return out
