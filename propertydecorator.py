class Student:
    def __init__(self, marks):
        self._marks = marks
    @property
    def marks(self):
        return self._marks
s1 = Student(90)
print(s1.marks)