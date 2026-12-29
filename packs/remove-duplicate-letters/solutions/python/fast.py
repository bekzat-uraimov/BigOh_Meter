class Solution:
    def removeDuplicateLetters(self, s):
        last, st = {ch: i for i, ch in enumerate(s)}, []
        for i, ch in enumerate(s):
            if ch not in st:
                while st and st[-1] > ch and last[st[-1]] > i:
                    st.pop()
                st.append(ch)
        return ''.join(st)
