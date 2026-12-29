class Solution:
    def findBottomLeftValue(self, root):
        q = [root]
        for x in q:
            if x.right:
                q.append(x.right)
            if x.left:
                q.append(x.left)
        return x.val
