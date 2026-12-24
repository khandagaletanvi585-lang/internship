#Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.
class teacher:
    def __init__(self):
        self.t_name=None
    def input_name(self):
        self.t_name=str(input("enter teacher name : "))
    def print_name(self):
        print(f"teacher name = {self.t_name}")
        
class course:
    def __init__(self,teacher):
        self.a=teacher
       
    def name(self):
        self.course1=str(input("enter course name : "))
        self.a.input_name()
    def display(self):
        print(f"course1 name = {self.course1}")
        self.a.print_name()
t=teacher()
c1=course(t)
c1.name()
c1.display()