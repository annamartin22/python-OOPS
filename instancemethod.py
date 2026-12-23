class Student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("Student:",self.name)

s1=Student("Anna")
s2=Student("Martin")
s1.show()
s2.show()