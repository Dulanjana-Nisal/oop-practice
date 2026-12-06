# Nested Classes in OOPs
class Company:
    class Employees:
        def __init__(self, name, role):
            self.name = name
            self.role = role
        
        def get_details(self):
            return f"{self.name} Employee doing {self.role} role"
    
    def __init__(self, name):
        self.name = name
        self.employees = []
        
    def add_employee(self, employee):
            self.employees.append(employee)
        
    def get_employees(self):
            return [employee for employee in self.employees]

company = Company("My own company")

# add employees to company
company.add_employee("Jon")
company.add_employee("Json")

# get employee details
print(company.Employees("Jon", "SE").role)

# get all employees
for employee in company.get_employees():
    print(employee)