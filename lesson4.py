class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.discount = 0

    def apply_discount(self, percentage):
        self.discount=percentage

    def get_final_price(self):
        return self.price * (1 - self.discount / 100)
        
product = Product("Laptop", 1000)

product.apply_discount(10)

print(product.get_final_price())
