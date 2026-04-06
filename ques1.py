class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name 
        self.price = price
        Product.count += 1

    def get_info(self):
        print(f"The price of {self.name} is {self.price} rupees.")

    @classmethod
    def get_count(cls):
         print(f"the total products in store = {cls.count}")

    @staticmethod
    def cal_discount(price, discount):
        final_price = price - (price * discount / 100)
        print(f"the discounted price is {final_price} rupees.")

p1 = Product("phone", 10_000)
p2 = Product("laptop", 60_000)
p3 = Product("pen", 10)

p1.cal_discount(10_000, 10)
