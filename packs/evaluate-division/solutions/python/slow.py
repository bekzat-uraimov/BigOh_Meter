class Solution:
    def calcEquation(self, equations, values, queries):
        known = {x for e in equations for x in e}
        out = []
        for a, b in queries:
            if a not in known or b not in known:
                out.append(-1.0)
                continue
            val, changed = {b: 1.0}, True
            while changed:
                changed = False
                for (x, y), v in zip(equations, values):
                    if y in val and x not in val:
                        val[x] = val[y] * v
                        changed = True
                    elif x in val and y not in val:
                        val[y] = val[x] / v
                        changed = True
            out.append(val.get(a, -1.0))
        return out
