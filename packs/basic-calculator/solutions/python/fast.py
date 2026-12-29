class Solution:
    def calculate(self, s):
        total, sign, num, st = 0, 1, 0, []
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch in '+-':
                total += sign * num
                num, sign = 0, 1 if ch == '+' else -1
            elif ch == '(':
                st.append((total, sign))
                total, sign = 0, 1
            elif ch == ')':
                total += sign * num
                num = 0
                prev, sg = st.pop()
                total, sign = prev + sg * total, 1
        return total + sign * num
