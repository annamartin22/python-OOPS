class Father:
    def house(self):
        print("Father has a house")

class Son(Father):
    def bike(self):
        print("Son has a bike")

class Daughter(Father):
    def car(self):
        print("Daughter has a car")

s1 = Son()
s1.house()
s1.bike()
d1 = Daughter()
d1.house()
d1.car()