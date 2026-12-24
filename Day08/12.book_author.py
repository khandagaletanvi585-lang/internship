#Create a class Author with name.create a class Book that has an 
#Author object. Display book and author details.
class author:
    def __init__(self):
        self.a_name=None
    def input_name(self):
        self.a_name=str(input("enter author name : "))
    def print_name(self):
        print(f"author name = {self.a_name}")
class book:
    def __init__(self):
        self.a=author()
    def name(self):
        self.name1=str(input("enter book name : "))
        self.a.input_name()
    def display(self):
        print(f"book name = {self.name1}")
        self.a.print_name()
b1=book()
b1.name()
b1.display()
    