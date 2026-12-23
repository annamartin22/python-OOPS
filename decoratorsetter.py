class Student:
    def __init__(self,marks):
        self._marks=marks
    @property
    def marks(self):
        return self._marks
    @marks.setter
    def marks(self,value):
        if value >= 0 and value <= 100:
            self._marks=value
        else:
            print("Invalid marks")

s1=Student(90)
s1.marks=85
print(s1.marks)
s1.marks=199