class Solution:
    def getMinimumDifference(self, root):
        best, prev, st = float('inf'), float('-inf'), []
        while st or root:
            while root:
                st.append(root)
                root = root.left
            root = st.pop()
            best = min(best, root.val - prev)
            prev = root.val
            root = root.right
        return best
