# Abstract classes
from abc import ABC, abstractmethod

# Parent Class
class Animals(ABC):
    
    @abstractmethod
    def eat(self): # incomplete object
        pass

    @abstractmethod
    def sleep(self): # incomplete object 
        pass

# Children Classes ( place that all incomplete abstracts class complete )
class Cat(Animals):
    def eat(self):
        print("Cats are eating")

    def sleep(self):
        print("Cats are Seeping")

class Dog(Animals):
    def eat(self):
        print("Dog are eating")

    def sleep(self):
        print("Dog are Seeping")

class Rat(Animals):
    def eat(self):
        print("Rat are eating")

    def sleep(self):
        print("Rat are Seeping")


cats = Cat()
cats.eat()