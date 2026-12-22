class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("Dog is barking")
class Cat(Animal):
    def drink(self):
        print("cat drink milk")       
d1 = Dog()
d2=Cat()
d1.eat()
d1.bark()
d2.drink()