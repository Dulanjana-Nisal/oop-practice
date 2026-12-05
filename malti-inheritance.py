# Multi Inheritance and Multi level Inheritance

# Grand Parent Class
class Cars:
    def __init__(self, name):
        self.name = name
        print(f"This is {name} car")

# Parent Classes
class Luxury_Cars(Cars):
    def riches(self):
        print(f"{self.name} for riches peoples")

class Normal_Cars(Cars):
    def mids(self):
        print(f"{self.name} for mid level peoples")

# Children Classes
class Maserati(Luxury_Cars):
    pass

class Bugatti(Luxury_Cars):
    pass

class Toyota(Normal_Cars):
    pass

class Tesla(Normal_Cars, Luxury_Cars):
    pass

# Executions
maserati = Maserati("Maserati Spider x")
bugatti = Bugatti("Bugatti Cheron")
toyota = Toyota("Toyota 234x")
tesla = Tesla("Tesla panthom")

tesla.riches()
maserati.riches()
toyota.mids()
bugatti.riches()