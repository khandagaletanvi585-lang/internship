#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class item:
    def __init__(self):
        self.i_name=None
        self.i_price=0.0
    def input_details(self):
        self.i_name=str(input("enter the item name...."))
        self.i_price=float(input("enter the item price..."))
    def display_details(self):
        print(f"item name = {self.i_name}")
        print(f"item price = {self.i_price}")
class cart:
    def __init__(self,i_list):
        self.item_list=i_list
    def input_d(self):
        for i in self.item_list:
            i.input_details()
    def display_all_details(self):
        for i in self.item_list:
            i.display_details()
i1=item()
i2=item()
items_list=[i1,i2]
c1=cart(items_list)
c1.input_d()
c1.display_all_details()
