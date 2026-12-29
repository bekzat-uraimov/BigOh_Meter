class Solution:
    def calculate(self, s):
        total = last = num = 0
        op = '+'
        for ch in s + '+':
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch != ' ':
                if op == '+':
                    total, last = total + last, num
                elif op == '-':
                    total, last = total + last, -num
                elif op == '*':
                    last *= num
                else:
                    last = int(last / num)
                op, num = ch, 0
        return total + last
