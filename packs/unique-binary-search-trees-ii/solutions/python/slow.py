class Solution:
    def generateTrees(self, n):
        found = {}
        for order in itertools.permutations(range(1, n + 1)):
            root = TreeNode(order[0])
            for v in order[1:]:
                x = root
                while True:
                    side = 'left' if v < x.val else 'right'
                    if getattr(x, side) is None:
                        setattr(x, side, TreeNode(v))
                        break
                    x = getattr(x, side)
            def text(x):
                return '(' + str(x.val) + text(x.left) + text(x.right) + ')' if x else '#'
            found.setdefault(text(root), root)
        return list(found.values())
