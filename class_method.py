# Class method in OOP
class Zoo:

    animal_count = 0
    average_age = 0

    def __init__(self, name, age):
        self.name = name
        Zoo.animal_count += 1
        Zoo.average_age += age
    
    @classmethod # create classmethod
    def calculate_animal_count(cls): # create method using classmethod (cls)
        return f"Animal Count: {cls.animal_count}"

    @classmethod # create classmethod
    def calculate_average_age(cls): # create method using classmethod (cls)
        if cls.animal_count == 0:
            return "Zoo is empty"
        
        return f"Average age: {cls.average_age / cls.animal_count: .2f}"


# execution
animal_1 = Zoo("Lion", 10)
animal_2 = Zoo("Tiger", 1)
animal_3 = Zoo("Ant", 5)
animal_4 = Zoo("Spider", 20)
animal_5 = Zoo("Elephant", 5)
animal_6 = Zoo("Cat", 9)
animal_7 = Zoo("Female Lion", 3)

print(Zoo.calculate_animal_count())
print(Zoo.calculate_average_age())