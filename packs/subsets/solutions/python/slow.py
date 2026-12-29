class Solution:
    def subsets(self, nums):
        seen, st = {()}, [()]
        while st:
            s = st.pop()
            for x in nums:
                if x not in s:
                    t = tuple(sorted(s + (x,)))
                    if t not in seen:
                        seen.add(t)
                        st.append(t)
        return [list(s) for s in seen]
