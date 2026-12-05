# Inheritance
class Cars: # Parent class
    def __init__(self, name):
        self.name = name
        self.is_available = True

# Child classes
class Car1(Cars):
    def color(self):
        print(f"{self.name} Car color is Black")

class Car2(Cars):
    def color(self):
        print(f"{self.name} Car color is Red")

class Car3(Cars):
    def color(self):
        print(f"{self.name} Car color is Blue")

 # execution 
car_1 = Car1("Benz")
car_2 = Car2("Maserati")
car_3 = Car3("Bugatti")

print(car_1.name)
print(car_2.name)
print(car_3.name)

car_1.color()
car_2.color()
car_3.color()
