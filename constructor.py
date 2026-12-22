class Student:
    def __init__(self, name):
        self.name = name
    def display(self):
        print("Name:", self.name)
s1 = Student("Anna")
s1.display()





class Student:

    def __init__(self):
        print("Student created")

s1 = Student()