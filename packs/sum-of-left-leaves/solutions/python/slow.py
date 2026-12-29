class Solution:
    def sumOfLeftLeaves(self, root):
        seen = {}
        def go(node, path):
            if node:
                seen[path] = node.val
                go(node.left, path + 'L')
                go(node.right, path + 'R')
        go(root, '')
        return sum(v for p, v in seen.items() if p.endswith('L') and p + 'L' not in seen and p + 'R' not in seen)
