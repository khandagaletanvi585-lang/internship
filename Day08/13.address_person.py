#Create a class Address with city and state.
#Create a class Person that has an Address object.
#Display person and address details
class address:
    def __init__(self):
        self.city=None
        self.state=None
    def input_name(self):
        self.city=str(input("enter author city : "))
        self.state=str(input("enter author state : "))
    def print_name(self):
        print(f"city name = {self.city}")
        print(f"state name = {self.state}")
class person:
    def __init__(self):
        self.a=address()
    def name(self):
        self.person1=str(input("enter person name : "))
        self.a.input_name()
    def display(self):
        print(f"person1 name = {self.person1}")
        self.a.print_name()
p1=person()
p1.name()
p1.display()
    