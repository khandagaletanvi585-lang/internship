#Create a class Person with attributes: name and age.
#Create an object and print its details.
class Person:
    def __init__(self,name:str,age:int):
        self.name=name
        self.age=age
    def print_details(self):
        print(f"name : {self.name}")
        print(f"age : {self.age}")
p1=Person("Tanvi",20)
p1.print_details()        
    