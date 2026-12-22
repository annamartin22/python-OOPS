class Father:
    def house(self):
        print("Father has a house")

class Mother:
    def gold(self):
        print("Mother make food")

class Son(Father, Mother):
    def bike(self):
        print("Son has a bike")

class Grandson(Son):
    pass
g1 = Grandson()
g1.house()
g1.gold()
g1.bike()