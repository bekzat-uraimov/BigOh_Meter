class Solution:
    def removeStones(self, stones):
        left, groups = [tuple(s) for s in stones], 0
        while left:
            st, groups = [left.pop()], groups + 1
            while st:
                x, y = st.pop()
                near = [s for s in left if s[0] == x or s[1] == y]
                left = [s for s in left if s[0] != x and s[1] != y]
                st += near
        return len(stones) - groups
