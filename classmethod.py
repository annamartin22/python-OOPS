class Student:
    college = "ABC College"
    @classmethod
    def show(cls):
        print(cls.college)
Student.show()


class Student:
    college = "ABC College"
    @classmethod
    def change(cls, new_name):
        cls.college = new_name
Student.change("XYZ College")
print(Student.college)
