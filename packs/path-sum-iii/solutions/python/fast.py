class Solution:
    def pathSum(self, root, targetSum):
        seen = defaultdict(int)
        seen[0] = 1
        def go(node, s):
            if not node:
                return 0
            s += node.val
            c = seen[s - targetSum]
            seen[s] += 1
            c += go(node.left, s) + go(node.right, s)
            seen[s] -= 1
            return c
        return go(root, 0)
