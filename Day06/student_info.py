#Create a dictionary containing a student's name, age, roll 
#number, and marks. 
#• Display all the details. 
#• Update the student's marks. 
#• Add a new key called grade. 
def std():
    student={"name" : "XYZ",
             "age" : "20",
             "roll_no" : "31",
             "marks" : "90"
             }
    print(f"student info : ")
    for i in student.items():
        print(f"{i}")
    print(f"-"*80)
    print(f"after updating mark : ")
    student["marks"]='95'
    for i in student.items():
        print(f"{i}")
    print(f"-"*80)
    print(f"after adding grade")
    student["grade"]='A'
    for i in student.items():
        print(f"{i}")
std()