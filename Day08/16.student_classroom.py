#Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names
class student:
    def __init__(self):
        self.s_name=None
    def input_name(self):
        self.s_name=str(input("enter the student name : "))
    def display_name(self):
        print(f"student name = {self.s_name}")
class classroom:
    def __init__(self,students):
        self.s_list=students
    def input_nam(self):
        for s1 in self.s_list:
            s1.input_name()
    def display_all_student(self):
        for s1 in self.s_list:
            s1.display_name()
s1=student()
s2=student()
student_list=[s1,s2]

c1=classroom(student_list)
c1.input_nam()
c1.display_all_student()
