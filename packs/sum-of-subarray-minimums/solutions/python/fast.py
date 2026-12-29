class Solution:
    def sumSubarrayMins(self, arr):
        st, total, cur = [], 0, 0
        for i, x in enumerate(arr):
            while st and arr[st[-1]] >= x:
                j = st.pop()
                cur -= arr[j] * (j - (st[-1] if st else -1))
            cur += x * (i - (st[-1] if st else -1))
            st.append(i)
            total += cur
        return total % (10**9 + 7)
