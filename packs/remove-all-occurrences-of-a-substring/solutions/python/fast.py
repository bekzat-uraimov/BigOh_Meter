class Solution:
    def removeOccurrences(self, s, part):
        fail, k, m = [0] * len(part), 0, len(part)
        for i in range(1, m):
            while k and part[i] != part[k]:
                k = fail[k - 1]
            k += part[i] == part[k]
            fail[i] = k
        st, state = [], [0]
        for ch in s:
            k = state[-1]
            while k and ch != part[k]:
                k = fail[k - 1]
            k += ch == part[k]
            st.append(ch)
            state.append(k)
            if k == m:
                del st[-m:], state[-m:]
        return ''.join(st)
