# Static method in OOP
class Employee:

    def __init__(self, name, role):
        self.name = name
        self.role = role
    
    def get_details(self):
        return f"{self.name} Employee is {self.role}"
    
    @staticmethod # Use static method
    def welcome_note(name, role):
        return f"Hello {name} welcome to your {role} role"

# executions
welcome_print = Employee.welcome_note("Aline", "Software Engineer") # dont need to create Employee(). just select static method in class
print(welcome_print)

details = Employee("Jon", "Manager")
print(details.get_details())