class Solution:
    def kthSmallest(self, root, k):
        vals, st = [], [root]
        while st:
            node = st.pop()
            if node:
                vals.append(node.val)
                st += [node.left, node.right]
        for _ in range(k - 1):
            vals.remove(min(vals))
        return min(vals)
