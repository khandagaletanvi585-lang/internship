#Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details.
class engine:
    def __init__(self):
        self.power=None
    def input_power(self):
        self.power=int(input("enter power : "))
    def display(self):
        print(f"engine power = {self.power}")
class car :
    def __init__(self):
        self.e=engine()
        self.brand=None
        self.model=None

    def input_details(self):
        self.brand=str(input("enter brand : "))
        self.model=str(input("enter model : "))
        self.e.input_power()
    def print_details(self):
        print(f"brand : {self.brand}")
        print(f"model : {self.model}")
        self.e.display()
c1=car()
c1.input_details()
c1.print_details()