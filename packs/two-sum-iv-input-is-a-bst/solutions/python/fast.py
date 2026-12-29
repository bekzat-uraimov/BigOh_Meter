class Solution:
    def findTarget(self, root, k):
        seen, st = set(), [root]
        while st:
            x = st.pop()
            if x:
                if k - x.val in seen:
                    return True
                seen.add(x.val)
                st += [x.left, x.right]
        return False
