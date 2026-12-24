#Create a class Circle with radius.
#Add a method to calculate the area.
class circle:
    def __init__(self):
        print(f"inside the initializer")
    def input_radius(self):
        self.radius=float(input("enter the radius : "))
    def cal_area(self):
        return 3.14*self.radius*self.radius
c1=circle()
c1.input_radius()
area=c1.cal_area()
print(f"area = {area}")