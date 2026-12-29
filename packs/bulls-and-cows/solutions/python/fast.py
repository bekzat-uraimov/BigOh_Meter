class Solution:
    def getHint(self, secret, guess):
        bulls = sum(a == b for a, b in zip(secret, guess))
        both = sum(min(secret.count(d), guess.count(d)) for d in '0123456789')
        return f'{bulls}A{both - bulls}B'
