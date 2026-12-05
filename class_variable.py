class Students():

    # class variables
    grad_year = "2025"
    student_count = 0

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Students.student_count += 1
    
student_1 = Students('John', 23)
student_2 = Students('Nisan', 31)
student_3 = Students('Zone', 21)
student_4 = Students('Loki', 25)
student_5 = Students('Bob', 23)

print(f"My Graduation {Students.grad_year} of year have {Students.student_count} Students")
print(student_1.name," and age", student_1.age)
print(student_2.name," and age", student_2.age)
print(student_3.name," and age", student_3.age)
print(student_4.name," and age", student_4.age)
print(student_5.name," and age", student_5.age)
    