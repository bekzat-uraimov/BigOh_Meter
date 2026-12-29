class Solution:
    def judgeCircle(self, moves):
        opposite = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
        for m in moves:
            balance = 0
            for x in moves:
                if x == m:
                    balance += 1
                elif x == opposite[m]:
                    balance -= 1
            if balance:
                return False
        return True
