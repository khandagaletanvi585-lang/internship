name=str(input("Enter the name : "))
marks=int(input("Enter the marks : "))
def student_result(name,marks):
    print(f"name = {name} marks = {marks}")
    if(marks>=40):
        print(f"{name} is pass")
    else:
        print(f"{name} is fail")
student_result(name,marks)
