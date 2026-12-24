#Create a class Book with title and author.
#Add a method to display book details
class book:
    def __init__(self):
        print(f"inside the initializer")
    def input_details(self):
        self.title=str(input("enter the title : "))
        self.author=str(input("enter the author : "))
    def print_details(self):
        return print(f"title : {self.title} author : {self.author}")
b1=book()
b1.input_details()
b1.print_details()