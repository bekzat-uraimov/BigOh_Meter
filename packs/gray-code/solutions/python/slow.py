class Solution:
    def grayCode(self, n):
        path = [0]
        while len(path) < 1 << n:
            for b in range(n):
                x = path[-1] ^ 1 << b
                if x not in path:
                    path.append(x)
                    break
        return path
