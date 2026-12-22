class Bank:
    def __init__(self):
        self.__balance = 1000
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        self.__balance = amount
        
b = Bank()
print("Old balance:", b.get_balance())
b.set_balance(5000)
print("New balance:", b.get_balance())



class Bank:
    def __init__(self):
        self.__balance = 1000
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")
b = Bank()
b.set_balance(5000)
print("Balance:", b.get_balance())
b.set_balance(-200)
print("Balance:", b.get_balance())