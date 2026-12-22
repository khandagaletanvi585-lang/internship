# Unique Student Attendance 
#• Create two sets representing students attending classes on 
#Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.
def student():
    monday=set()
    n=int(input("enter no of student who attended on monday : "))
    for num in range(n):
        num=str(input("student : "))
        monday.add(num) 
    print(f"set_1 = {monday}")
    tuesday=set()
    n=int(input("enter no of student who attended on tuesday : "))
    for num in range(n):
        num=str(input("student : "))
        tuesday.add(num) 
    print(f"set_1 = {tuesday}")
    both_days=monday & tuesday
    print(f"student present on both days = {both_days}")
    print(f"student only present on monday = {monday}")
    print(f"student only present on tuesday = {tuesday}")
student()