class Solution:
    def findCircleNum(self, isConnected):
        left, count = set(range(len(isConnected))), 0
        while left:
            st = [left.pop()]
            count += 1
            while st:
                row = isConnected[st.pop()]
                new = [j for j in left if row[j]]
                left.difference_update(new)
                st += new
        return count
