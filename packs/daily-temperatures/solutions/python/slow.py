class Solution:
    def dailyTemperatures(self, temperatures):
        out = []
        for i in range(len(temperatures)):
            d = 0
            for j in range(i + 1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    d = j - i
                    break
            out.append(d)
        return out
