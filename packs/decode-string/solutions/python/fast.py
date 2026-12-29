class Solution:
    def decodeString(self, s):
        st, cur, k = [], [], 0
        for ch in s:
            if ch.isdigit():
                k = k * 10 + int(ch)
            elif ch == '[':
                st.append((cur, k))
                cur, k = [], 0
            elif ch == ']':
                prev, times = st.pop()
                prev.append(''.join(cur) * times)
                cur = prev
            else:
                cur.append(ch)
        return ''.join(cur)
