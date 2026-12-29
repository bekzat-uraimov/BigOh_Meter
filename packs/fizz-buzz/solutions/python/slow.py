class Solution:
    def fizzBuzz(self, n):
        threes, fives, out = list(range(3, n + 1, 3)), list(range(5, n + 1, 5)), []
        for i in range(1, n + 1):
            s = ('Fizz' if i in threes else '') + ('Buzz' if i in fives else '')
            out.append(s or str(i))
        return out
