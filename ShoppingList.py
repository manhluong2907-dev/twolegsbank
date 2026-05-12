class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__ (self):
        self.list = []
    
    def add_product(self, product):
        self.list.append(product)

    def show_cart(self):
        for i in self.list:
            print(i.name, " ", i.price)

    def total_price(self):
        total = 0
        for i in self.list:
            total += i.price
        return total

cart = ShoppingCart()

p1 = Product("Apple",10)
p2 = Product("Milk",20)

cart.add_product(p1)
cart.add_product(p2)

cart.show_cart()

print("Total:", cart.total_price())
