class Solution:
    def minRemoveToMakeValid(self, s):
        a, st = list(s), []
        for i, ch in enumerate(s):
            if ch == '(':
                st.append(i)
            elif ch == ')':
                if st:
                    st.pop()
                else:
                    a[i] = ''
        for i in st:
            a[i] = ''
        return ''.join(a)
