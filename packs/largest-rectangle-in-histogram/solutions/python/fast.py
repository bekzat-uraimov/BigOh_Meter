class Solution:
    def largestRectangleArea(self, heights):
        st, best = [-1], 0
        heights.append(0)
        for i, h in enumerate(heights):
            while heights[st[-1]] > h:
                top = heights[st.pop()]
                best = max(best, top * (i - st[-1] - 1))
            st.append(i)
        heights.pop()
        return best
