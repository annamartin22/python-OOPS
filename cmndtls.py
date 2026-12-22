class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print(self.name, self.age)

class Student(Person):
    def study(self):
        print("Student is studying")
class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")

s1 = Student("Anna", 22)
s1.display()
s1.study()
t1 = Teacher("Martin", 45)
t1.display()
t1.teach()