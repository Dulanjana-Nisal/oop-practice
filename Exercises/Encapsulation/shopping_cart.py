# Shopping Cart System
from decimal import Decimal

MAX_QTY = 10

class CartItem:
    def __init__(self, name, price, quantity=0):

        if(name == ""):
            raise ValueError("Name should not be empty")
        
        if(Decimal(str(price)) <= 0):
            raise ValueError("Price should be grater that 0")
        
        if(type(quantity) == "<input 'float'>"):
            raise ValueError("Quantity should no be float")

        self.__name = name
        self.__price = Decimal(str(price))
        self.__quantity = 0
        self.quantity = quantity

    @property
    def name(self):
        return self.__name
    
    @property
    def price(self):
        return self.__price

    @property
    def quantity(self):
        return self.__quantity
    
    @quantity.setter
    def quantity(self, value):
        if value < 1:
            raise ValueError('Quantity must be grater that 0')

        total_qty = self.__quantity + value

        if total_qty > 10:
            raise ValueError("Cant add more that 10")
        
        self.__quantity = total_qty

    @property
    def subtotal(self):
        total = self.__quantity * self.__price
        return total


class ShoppingCart:
    def __init__(self):
        self.__items = {}
    
    def add_item(self, name, price, qty=0):
        exist_items = self.__items.get(name)
        if exist_items is None:
            create_items = CartItem(name, price, qty)
            self.__items[name] = create_items

            return self.__items.get(name)
        
        exist_items.quantity = qty # increase quantity in exist items


    def remove_item(self, name):
        exist_items = self.__items.get(name)
        if exist_items is None:
            raise ValueError("Items is not in cart")
        
        self.__items.pop(name)

    def update_qty(self, name, quantity):
        exist_items = self.__items.get(name)
        if exist_items is None:
            raise ValueError("Items is not in cart")
        
        self.__items[name].quantity = quantity

    @property
    def items(self):
        items_values = tuple((i.name, i.price, i.quantity, i.subtotal) for i in self.__items.values())
        return items_values
    @property
    def total(self):
        return sum(item.subtotal for item in self.__items.values())

    def clear(self):
        self.__items.clear()



# Executions
cart = ShoppingCart()
cart.add_item("Keyboard", 49.99, 1)
cart.add_item("Mouse", 19.50, 2)
cart.add_item("Keyboard", 49.99, 1)    # same item, so the quantity becomes 2

assert cart.total == Decimal("138.98")
assert len(cart.items) == 2

# Changing the snapshot must NOT change the cart
snapshot = cart.items
try:
    snapshot.append(("Hack", 0, 1, 0))       # a tuple has no append
except AttributeError:
    pass
assert len(cart.items) == 2

# total is read-only
try:
    cart.total = 1
    print("FAIL: total was changed")
except AttributeError:
    print("OK: total is read-only")

# invalid operations must raise ValueError
bad_ops = [
    lambda: cart.add_item("", 10),            # empty name
    lambda: cart.add_item("Pen", -5),         # negative price
    lambda: cart.add_item("Pen", 5, 0),       # quantity 0
    lambda: cart.add_item("Pen", 5, 2.5),     # non-integer quantity
    lambda: cart.update_qty("Mouse", 11),     # over the max
    lambda: cart.update_qty("Laptop", 1),     # not in the cart
    lambda: cart.remove_item("Laptop"),       # not in the cart
]
for op in bad_ops:
    try:
        op()
        print("FAIL: should have raised ValueError")
    except ValueError as e:
        print("OK:", e)

assert cart.total == Decimal("138.98")        # the failed operations changed nothing