class Solution:
    def sortPeople(self, names, heights):
        for end in range(len(names) - 1, 0, -1):
            for i in range(end):
                if heights[i] < heights[i + 1]:
                    heights[i], heights[i + 1] = heights[i + 1], heights[i]
                    names[i], names[i + 1] = names[i + 1], names[i]
        return names
