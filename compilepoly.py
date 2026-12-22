class Calculator:
    def add(self,a,b=0,c=0):
        print(a+b+c)
O1 = Calculator()
O1.add(10)
O1.add(10, 20)
O1.add(10, 20, 30)