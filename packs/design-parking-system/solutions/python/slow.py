class ParkingSystem:
    def __init__(self, big, medium, small):
        self.size = [0, big, medium, small]
        self.cars = []

    def addCar(self, carType):
        c = 0
        for x in self.cars:
            c += x == carType
        if c == self.size[carType]:
            return False
        self.cars.append(carType)
        return True
