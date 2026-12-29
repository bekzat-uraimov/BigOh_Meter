class ParkingSystem:
    def __init__(self, big, medium, small):
        self.left = [0, big, medium, small]

    def addCar(self, carType):
        if not self.left[carType]:
            return False
        self.left[carType] -= 1
        return True
