#Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details.

class Employee:
    def __init__(self):
        self.e_name = None
        self.e_salary = 0.0

    def input_details(self):
        self.e_name = input("Enter employee name: ")
        self.e_salary = float(input("Enter employee salary: "))

    def display_details(self):
        print("Employee Name:", self.e_name)
        print("Employee Salary:", self.e_salary)

class Company:
    def __init__(self, employee_list):
        self.e_list = employee_list

    def input_d(self):
        for e in self.e_list:
            e.input_details()

    def display_all_employee(self):
        for e in self.e_list:
            e.display_details()


e1 = Employee()
e2 = Employee()

employee_list = [e1, e2]

c1 = Company(employee_list)

c1.input_d()
c1.display_all_employee()
