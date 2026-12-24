#Create a class Student with name and marks.
#Add a method to display student details.
class student:
    def __init__(self):
        print(f"inside the initializer")
    def input_details(self):
        self.name=str(input("enter the name : "))
        self.marks=float(input("enter the marks : "))
    def print_details(self):
        return print(f"name : {self.name} marks : {self.marks}")
s1=student()
s1.input_details()
s1.print_details()