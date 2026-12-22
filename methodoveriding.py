class Father:
    def show(self):
        print("This is Father")
        print("hiiiiiii")
class Son(Father):
    def show(self):
        super().show()
        print("This is Son")
s2=Son()
s2.show()

