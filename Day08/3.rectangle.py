#Create a class Rectangle with length and width.
#Add a method to calculate and return the area.
class rectangle:
    def __init__(self):
        print(f"Inside the initializer")
    def input_detals(self):
        self.length=float(input("enter the length : "))
        self.breadth=float(input("enter the breadth : "))
    def cal_area(self):
       return self.length*self.breadth
r1=rectangle()
r1.input_detals()
area=r1.cal_area()
print(f"area = {area}")
