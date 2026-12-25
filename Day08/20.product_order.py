#Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount

class product:
    def __init__(self):
        self.p_name = None
        self.p_price = 0.0

    def input_details(self):
        self.p_name = input("Enter product name: ")
        self.p_price = float(input("Enter product price: "))

    def display_details(self):
        print(f"Product name: {self.p_name}")
        print(f"Product price: {self.p_price}")


class order:
    def __init__(self, product_list):
        self.p_list = product_list

    def input_d(self):
        for p in self.p_list:
            p.input_details()

    def display_all_details(self):
        for p in self.p_list:
            p.display_details()

    def calculate_total(self):
        total = 0
        for p in self.p_list:
            total = total + p.p_price
        print("Total order amount:", total)


p1 = product()
p2 = product()

order_list = [p1, p2]

o1 = order(order_list)

o1.input_d()
o1.display_all_details()
o1.calculate_total()
