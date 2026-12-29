class Solution:
    def makeGood(self, s):
        st = []
        for ch in s:
            if st and st[-1] == ch.swapcase():
                st.pop()
            else:
                st.append(ch)
        return ''.join(st)
