class Solution:
    def lemonadeChange(self, bills):
        for last in range(len(bills)):
            fives = tens = 0
            for i in range(last + 1):
                if bills[i] == 5:
                    fives += 1
                elif bills[i] == 10:
                    fives, tens = fives - 1, tens + 1
                elif tens > 0:
                    fives, tens = fives - 1, tens - 1
                else:
                    fives -= 3
            if fives < 0:
                return False
        return True
