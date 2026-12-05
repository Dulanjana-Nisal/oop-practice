# supper in class -  this for use objects inside parent class inside children class without re code same thing
class Animals:
    def __init__(self, color, name):
        self.color = color
        self.name = name

    def describe(self):
        print(f"The {self.name} is {self.color} color")

class Cat(Animals):
    def __init__(self, color, name, age):
        super().__init__(color, name) # avoid code self.name and self.color again inside Cat class
        super().describe() # also can access describe function using supper without re write describe function again
        self.age = age

class Dog(Animals):
    def __init__(self, color, name, is_friendly):
        super().__init__(color,name) # avoid code self.name and self.color again inside Dog class
        self.is_friendly= is_friendly

class Lion(Animals):
    def __init__(self, color, name, location):
        super().__init__(color, name) # avoid code self.name and self.color again inside Lion class
        self.location = location

# executions
cat = Cat(color="orang", name="Samahan", age=5)
dog = Dog(color='black', name='bruno', is_friendly=True)
lion = Lion(color='brown', name='simba', location='zoo')

print(cat.name)
print(lion.location)
dog.describe()