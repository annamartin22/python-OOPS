class Payment:
    def pay(self):
        print("Payment processing")
p = Payment()
p.pay()




from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class GooglePay(Payment):
    def pay(self):
        print("Payment through Google Pay")
class PhonePe(Payment):
    def pay(self):
        print("Payment through PhonePe")
        
p1 = GooglePay()
p2 = PhonePe()
p1.pay()
p2.pay()