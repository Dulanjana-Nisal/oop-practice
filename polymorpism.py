# Polymorphism in OOP - Inheritance method
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def aria(self):
        pass

class Round(Shape):
    def __init__(self, line):
        self.line = line
    
    def aria(self):
        return self.line * 3.14

class Squire(Shape):
    def __init__(self, line):
        self.line = line
    
    def aria(self):
        return self.line * self.line

class Triangle(Shape):
    def __init__(self, line, height):
        self.line = line
        self.height = height
    
    def aria(self):
        return (self.line * self.height) / 2

shapes = [Round(12), Squire(10), Triangle(5,12)]

for shape in shapes:
    print(shape.aria())