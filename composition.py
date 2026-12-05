# Composition in OOP = parent class own children class but thats all classes are independent(can run one by one) "own-a" relationship
# Get Example as Car and there components

class Engine:
    def __init__(self, hose_power):
        self.hose_power = hose_power

class Wheels:
    def __init__(self, size):
        self.size = size

class Car:
    def __init__(self, brand, model, hose_power, wheels_size):
        self.brand = brand
        self.model = model
        self.hose_power = Engine(hose_power)
        self.wheels_size = [Wheels(wheels_size) for wheels_size in range(4)]

    def describe(self):
        return f"The {self.brand} {self.model} have {self.hose_power.hose_power} with {self.wheels_size[0].size} Wheel size"


# Execution
car_1 = Car("BMW", "M5", 600, 10)
print(car_1.describe())