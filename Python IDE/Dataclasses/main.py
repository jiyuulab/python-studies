# Python Classes & Dataclasses
class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.name} (x{self.quantity}): ${self.total()}"

cart = [
    Item("Mechanical Keyboard", 89.99, 1),
    Item("Wireless Mouse", 49.99, 2),
    Item("USB-C Cable", 12.50, 3),
]

for item in cart:
    print(item)

cart_total = sum([item.total() for item in cart])
print(f"\nGrand Total: ${round(cart_total, 2)}")
