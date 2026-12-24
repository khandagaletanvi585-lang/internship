#Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.
#Display mobile and battery details.
class battery:
    def __init__(self):
        self.capacity=None
    def input_capacity(self):
        self.capacity=int(input("enter capacity : "))
    def display(self):
        print(f"battery capacity  = {self.capacity}")
class mobile :
    def __init__(self):
        self.e=battery()
        self.brand=None
        self.model=None

    def input_details(self):
        self.brand=str(input("enter brand : "))
        self.model=str(input("enter model : "))
        self.e.input_capacity()
    def print_details(self):
        print(f"brand : {self.brand}")
        print(f"model : {self.model}")
        self.e.display()
m1=mobile()
m1.input_details()
m1.print_details()