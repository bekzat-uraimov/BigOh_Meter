class Solution:
    def carFleet(self, target, position, speed):
        fleets, slowest = 0, (0, 1)
        for p, s in sorted(zip(position, speed), reverse=True):
            if (target - p) * slowest[1] > slowest[0] * s:
                fleets += 1
                slowest = (target - p, s)
        return fleets
