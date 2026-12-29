class Solution:
    def carFleet(self, target, position, speed):
        c = 0
        for i in range(len(position)):
            a = target - position[i]
            c += not any(position[j] > position[i] and (target - position[j]) * speed[i] >= a * speed[j]
                         for j in range(len(position)))
        return c
