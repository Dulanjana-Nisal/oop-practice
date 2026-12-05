from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):
    # 1. Define the pay method here so it prints:
    # "Paid [amount] using Credit Card."
    def pay(self,amount):
        print(f"Paid {amount} using Credit Card.")


class Cash(Payment):
    # 2. Define the pay method here so it prints:
    # "Paid [amount] in Cash."
    def pay(self, amount):
        print(f"Paid {amount} using Cash.")


# This single function uses polymorphism
def process_payment(payment_method, amount):
    payment_method.pay(amount)

# Test your code:
card = CreditCard()
cash = Cash()

process_payment(card, 50)
process_payment(cash, 20)


# Final output
# Paid 50 using Credit Card.
# Paid 20 in Cash.
