class Solution:
    def kClosest(self, points, k):
        out = []
        while True:
            a, b = random.choice(points)
            p = a * a + b * b
            near = [q for q in points if q[0] ** 2 + q[1] ** 2 < p]
            same = [q for q in points if q[0] ** 2 + q[1] ** 2 == p]
            if k < len(near):
                points = near
            elif k <= len(near) + len(same):
                return out + near + same[:k - len(near)]
            else:
                out += near + same
                k -= len(near) + len(same)
                points = [q for q in points if q[0] ** 2 + q[1] ** 2 > p]
