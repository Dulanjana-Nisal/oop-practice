# Property in OOPs
class Users:
    def __init__(self, name, role):
        self._name = name
        self._role = role

    @property # Implement property for name method
    def name(self):
        return f"User name is {self._name}"
    
    @property # implement property for role method
    def role(self):
        return f"User role is {self._role}"

    @name.setter # set new value for name method using .setter
    def name(self, name):
        self._name = name
    
    @role.setter # set new value for role method using .setter
    def role(self, role):
        self._role = role

    @name.deleter # delete name method using .deleter
    def name(self):
        del self._name
        print("Delete name method")
    
    @role.deleter
    def role(self):
        del self._role
        print("Delete role method")

users = Users("Dulanjana", "Software Engineer")

users.name = "Nisal" # this is how Update new values in to class object not users.name("new value")
users.role = "AI Engineer"

del users.name # this is how delete method in classes
del users.role 

# print(users.name)
# print(users.role)