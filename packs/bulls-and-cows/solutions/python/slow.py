class Solution:
    def getHint(self, secret, guess):
        a = [x for x, y in zip(secret, guess) if x != y]
        b = [y for x, y in zip(secret, guess) if x != y]
        bulls, cows = len(secret) - len(a), 0
        for y in b:
            for i in range(len(a)):
                if a[i] == y:
                    a.pop(i)
                    cows += 1
                    break
        return str(bulls) + 'A' + str(cows) + 'B'
