class Solution:
    def delNodes(self, root, to_delete):
        cut, out = set(to_delete), []
        def go(x, is_root):
            if not x:
                return None
            gone = x.val in cut
            if is_root and not gone:
                out.append(x)
            x.left, x.right = go(x.left, gone), go(x.right, gone)
            return None if gone else x
        go(root, True)
        return out
