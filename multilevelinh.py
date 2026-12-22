class Grandfather:
    def land(self):
        print("Grandfather has land")

class Father(Grandfather):
    def house(self):
        print("Father has a house")

class Son(Father):
    def car(self):
        print("Son has a car")

s1 = Son()
s1.land()
s1.house()
s1.car()