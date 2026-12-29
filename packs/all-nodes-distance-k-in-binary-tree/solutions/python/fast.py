class Solution:
    def distanceK(self, root, target, k):
        parent, st = {root: None}, [root]
        while st:
            x = st.pop()
            for y in (x.left, x.right):
                if y:
                    parent[y] = x
                    st.append(y)
        level, seen = [target], {target}
        for _ in range(k):
            level = [y for x in level for y in (x.left, x.right, parent[x]) if y and y not in seen]
            seen.update(level)
        return [x.val for x in level]
