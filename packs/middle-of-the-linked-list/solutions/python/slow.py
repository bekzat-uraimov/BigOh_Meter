class Solution:
    def middleNode(self, head):
        def left(x):
            c = 0
            while x:
                c, x = c + 1, x.next
            return c
        before, x = 0, head
        while before < left(x) - 1:
            before, x = before + 1, x.next
        return x
