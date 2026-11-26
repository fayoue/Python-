from abc import ABC, abstractmethod


# i. Create an abstract class named Payment
class Payment(ABC):

  # ii. Define an abstract method named makePayment()
  @abstractmethod
  def makePayment(self):
    pass


# iii. Create a class named MobileMoneyPayment that inherits from Payment
class MobileMoneyPayment(Payment):

  # iv. Implement makePayment() in MobileMoneyPayment
  def makePayment(self):
    print("Payment made using Mobile Money")


# v. Create another class named CardPayment that inherits from Payment
class CardPayment(Payment):

  # vi. Implement makePayment() in CardPayment
  def makePayment(self):
    print("Payment made using Bank Card")


# vii. Create objects of both classes and call makePayment()
mobile_payment = MobileMoneyPayment()
card_payment = CardPayment()

mobile_payment.makePayment()
card_payment.makePayment()
