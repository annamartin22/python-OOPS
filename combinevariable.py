class Student:
    college = "ABC College"
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("College:", Student.college)

s1 = Student("Anna", 21)
s2 = Student("John", 22)
s1.display()
s2.display()